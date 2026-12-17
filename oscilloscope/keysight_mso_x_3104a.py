"""Keysight InfiniiVision MSO-X/DSO-X 3104A (серия 3000A X-Series).

Команды каналов/развёртки совпадают с Rigol, отличия серии 3000A
(по manuals/Keysight_3000X_ProgrammersGuide.pdf):
  * измерения: :MEASure:<item>? CHANnel<n> (не ITEM? <item>,CHANnel<n>),
    пункты называются по-другому (VAMPlitude вместо VAMP и т.д.);
  * :WAVeform:MODE RAWa — сырая память (в Rigol — RAW);
  * :WAVeform:PREamble? возвращает 16 полей (первые 10 совпадают с Rigol);
  * байты осциллограммы в BYTE-формате знаковые (дополнение до двух);
  * триггер: EITHer вместо RFAL; запроса статуса триггера и :TFORce нет.
"""

from .base_oscilloscope import (
    CommList, DeviceSpecs, BaseOscilloscope, Channel, MeasChannel, Trigger,
    WavePreamble,
)

mso_x_3104a_commands = CommList(
    # каналы / развёртка / триггер — те же команды, что у Rigol MSO5000
    set_display=":CHANnel{channel}:DISPlay {state}",
    ask_display=":CHANnel{channel}:DISPlay?",
    set_scale=":CHANnel{channel}:SCALe {scale_V}",
    ask_scale=":CHANnel{channel}:SCALe?",
    set_offset=":CHANnel{channel}:OFFSet {offset_V}",
    ask_offset=":CHANnel{channel}:OFFSet?",
    set_coupling=":CHANnel{channel}:COUPling {coupling}",
    ask_coupling=":CHANnel{channel}:COUPling?",
    set_probe=":CHANnel{channel}:PROBe {probe}",
    ask_probe=":CHANnel{channel}:PROBe?",

    set_timebase_scale=":TIMebase:SCALe {scale_s}",
    ask_timebase_scale=":TIMebase:SCALe?",
    set_timebase_offset=":TIMebase:OFFSet {offset_s}",
    ask_timebase_offset=":TIMebase:OFFSet?",

    set_trigger_channel=":TRIGger:EDGE:SOURce CHANnel{channel}",
    ask_trigger_channel=":TRIGger:EDGE:SOURce?",
    set_trigger_level=":TRIGger:EDGE:LEVel {level_V}",
    ask_trigger_level=":TRIGger:EDGE:LEVel?",
    set_trigger_rise=":TRIGger:EDGE:SLOPe POSitive",
    set_trigger_fall=":TRIGger:EDGE:SLOPe NEGative",
    set_trigger_both=":TRIGger:EDGE:SLOPe EITHer",
    # у 3000A нет ни статуса триггера, ни принудительного запуска:
    # Trigger.status / Trigger.force бросят NotImplementedError
    ask_trigger_status="",
    force_trigger="",

    ask_measure=":MEASure:{item}? CHANnel{channel}",

    set_wave_source=":WAVeform:SOURce CHANnel{channel}",
    set_wave_mode=":WAVeform:MODE {mode}",
    set_wave_format=":WAVeform:FORMat {format}",
    set_wave_start=":WAVeform:STARt {start}",
    set_wave_stop=":WAVeform:STOP {stop}",
    ask_wave_data=":WAVeform:DATA?",
    ask_wave_preamble=":WAVeform:PREamble?",
)

mso_x_3104a_specs = DeviceSpecs(
    num_channels=4,
    # RAW-память до 4 Mpts (3104A): читаем батчами STARt/STOP по 100k точек.
    wave_batch_points=100000,
)

# Токен свойства MeasChannel -> пункт :MEASure 3000A.
# Чего в серии 3000A нет — в карте отсутствует: свойство бросит
# NotImplementedError (PVRMs, VARIance, TVMAX/TVMIN, PSLewrate/NSLewrate,
# MARea/MPARea, счётчики импульсов/фронтов, NDUTy и обратные DELay/PHASe).
_ITEMS_3000A = {
    'VPP': 'VPP',
    'VMAX': 'VMAX',
    'VMIN': 'VMIN',
    'VTOP': 'VTOP',
    'VBASe': 'VBASE',
    'VAMP': 'VAMPlitude',
    'VAVG': 'VAVerage',
    'VRMS': 'VRMS',
    'VUPPer': 'VUPper',
    'VMID': 'VMID',
    'VLOWer': 'VLOWer',
    'OVERshoot': 'OVERshoot',
    'PREShoot': 'PREShoot',
    'PERiod': 'PERiod',
    'FREQuency': 'FREQuency',
    'RTIMe': 'RISetime',
    'FTIMe': 'FALLtime',
    'PWIDth': 'PWIDth',
    'NWIDth': 'NWIDth',
    'PDUTy': 'DUTYcycle',
    'RRDelay': 'DELay',      # DELay 3000A = от середины фронта CH1 до CH2
    'RRPHase': 'PHASe',
}


class MSOXMeasChannel(MeasChannel):
    """Измерения с токенами :MEASure серии 3000A."""

    def _measure_item(self, item: str, return_int: bool = False) -> float:
        item_3000a = _ITEMS_3000A.get(item)
        if item_3000a is None:
            raise NotImplementedError(
                f'В 3000A X-Series нет измерения {item}')
        return super()._measure_item(item_3000a, return_int)

    def _measure_item2(self, item: str, other_channel: int) -> float:
        item_3000a = _ITEMS_3000A.get(item)
        if item_3000a is None:
            raise NotImplementedError(
                f'В 3000A X-Series нет измерения {item}')
        return super()._measure_item2(item_3000a, other_channel)

    def get_raw_data(self) -> tuple[list[float], list[float]]:
        """Осциллограмма из памяти (у 3000A режим называется RAWa)."""
        return self._read_wave(mode='RAWa')

    def _preamble(self) -> WavePreamble:
        """PREamble? 3000A возвращает 16 полей; первые 10 — как у Rigol."""
        answer = self._device._ask_parameter(self._comm_list.ask_wave_preamble)
        parts = [p.strip() for p in answer.split(',')]
        if len(parts) != 16:
            raise RuntimeError(
                f'PREamble вернул {len(parts)} значений вместо 16: {answer!r} '
                f'(виртуальный прибор? нет соединения?)'
            )
        fmt, typ, points, count = (int(float(p)) for p in parts[:4])
        xinc, xorig, xref, yinc, yorig, yref = (float(p) for p in parts[4:10])
        return WavePreamble(fmt, typ, points, count, xinc, xorig, xref,
                            yinc, yorig, yref)

    @staticmethod
    def _decode(payload: bytes, preamble: WavePreamble) -> list[float]:
        """BYTE-байты 3000A знаковые: 128..255 -> -128..-1."""
        codes = MeasChannel._decode(payload, preamble)
        if preamble.format == 0:
            codes = [code - 256 if code > 127 else code for code in codes]
        return codes


class KeysightTrigger(Trigger):
    """Триггер 3000A: статуса и force-запуска у прибора нет."""

    @property
    def status(self) -> str:
        raise NotImplementedError(
            'У 3000A X-Series нет запроса состояния триггера')

    def force(self):
        raise NotImplementedError(
            'У 3000A X-Series нет принудительного запуска (:TFORce)')


class KeysightChannel(Channel):
    def __init__(self, num_channel: int, device, comm_list: CommList,
                 specs: DeviceSpecs):
        super().__init__(num_channel, device, comm_list, specs)
        self.meas = MSOXMeasChannel(num_channel, device, comm_list, specs)


class MSOX3104A(BaseOscilloscope):
    """Keysight InfiniiVision 3000A X-Series (DSOX/MSOX 3012A..3154A)."""

    def __init__(self, port: str = ''):
        super().__init__(port, mso_x_3104a_commands, mso_x_3104a_specs,
                         channel_cls=KeysightChannel)
        self.trigger = KeysightTrigger(self, self._comm_list)


# DSO-X — то же семейство без опции логического анализатора.
DSOX3104A = MSOX3104A


if __name__ == '__main__':
    scope = MSOX3104A('USB0::0x0957::0x1797::MYxxxxxxxx::INSTR')  # подставить адрес
    with scope:
        # спросил -> установил -> спросил опять
        print('CH1 scale  =', scope.channel_1.set.scale, 'В/дел')
        scope.channel_1.set.scale = 0.05
        print('CH1 scale  =', scope.channel_1.set.scale, 'В/дел')

        print('timebase   =', scope.set.scale, 'с/дел')
        scope.set.scale = 1e-3
        print('timebase   =', scope.set.scale, 'с/дел')

        print('trig level =', scope.trigger.level, 'В')
        scope.trigger.level = 0.3
        print('trig level =', scope.trigger.level, 'В')

        scope.trigger.channel = 1
        scope.trigger.rise()
        scope.run()
        print('CH1 Vpp   =', scope.channel_1.meas.vpp, 'В')
        print('CH1 freq  =', scope.channel_1.meas.frequency, 'Гц')
        times, volts = scope.channel_1.meas.get_data()
        print(f'CH1 screen data: {len(volts)} points')
