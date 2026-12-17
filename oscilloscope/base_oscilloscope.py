from ..base_classes import VisaComp
from dataclasses import dataclass
from time import sleep
import re


def _check_channel_exists(num_channel: int, num_channels: int) -> None:
    """channel_1..4 создаются всегда (ради подсказок IDE), поэтому обращение
    к «лишнему» каналу прибора ловим здесь — иначе его команды без {channel}
    молча уйдут в реальный выход."""
    if num_channel > num_channels:
        raise ValueError(
            f'Канал {num_channel} не существует: у прибора {num_channels} кан.'
        )


@dataclass
class CommList:
    """Набор команд осциллографа.

    Токены измерений ({item}) в командах не живут — зашиты в свойства
    MeasChannel, потому что во всех сериях Rigol они одинаковые
    (:MEASure:ITEM VPP,CHANnel1). Различаются только формы команд.
    """

    # Управление сбором (одинаково во всех сериях Rigol)
    run: str = ':RUN'
    stop: str = ':STOP'
    single: str = ':SINGle'
    autoscale: str = ':AUToscale'

    # Вертикальная развёртка канала
    set_display: str = ''
    ask_display: str = ''
    set_scale: str = ''
    ask_scale: str = ''
    set_offset: str = ''
    ask_offset: str = ''
    set_coupling: str = ''
    ask_coupling: str = ''
    set_probe: str = ''       # коэффициент щупа, если прибор его поддерживает
    ask_probe: str = ''

    # Горизонтальная развёртка
    set_timebase_scale: str = ''
    ask_timebase_scale: str = ''
    set_timebase_offset: str = ''
    ask_timebase_offset: str = ''

    # Триггер (edge). Тип фронта — отдельные команды (rise/fall/both),
    # строковых режимов в API нет.
    set_trigger_channel: str = ''
    ask_trigger_channel: str = ''
    set_trigger_level: str = ''
    ask_trigger_level: str = ''
    set_trigger_rise: str = ''
    set_trigger_fall: str = ''
    set_trigger_both: str = ''
    ask_trigger_status: str = ''
    force_trigger: str = ':TFORce'

    # Измерения (кнопка MEAS)
    ask_measure: str = ''

    # Выгрузка сырых данных
    set_wave_source: str = ''
    set_wave_mode: str = ''
    set_wave_format: str = ''
    set_wave_start: str = ''  # пусто → батчи не поддерживаются, читаем одним блоком
    set_wave_stop: str = ''
    ask_wave_data: str = ''
    ask_wave_preamble: str = ''


@dataclass
class DeviceSpecs:
    num_channels: int = 4
    # Макс. точек за один :WAVeform:DATA? в BYTE-формате (DS1000Z: 250000,
    # WORD: 125000). Если в памяти больше — читаем батчами STARt/STOP.
    wave_batch_points: int = 250000


@dataclass
class WavePreamble:
    """10 параметров осциллограммы из :WAVeform:PREamble?.

    format: 0=BYTE, 1=WORD, 2=ASC;  type: 0=NORMal, 1=MAXimum, 2=RAW.
    """
    format: int
    type: int
    points: int
    count: int          # число усреднений (в остальных режимах 1)
    xincrement: float   # с между соседними точками
    xorigin: float      # время первой точки
    xreference: float   # опорная точка по X (всегда 0)
    yincrement: float   # В на единицу кода
    yorigin: float      # вертикальное смещение относительно опоры
    yreference: float   # опорная точка по Y (всегда 0)


class SetChannel:
    """Вертикальная развёртка канала."""

    def __init__(self, num_channel: int, device: VisaComp, comm_list: CommList,
                 specs: DeviceSpecs):
        self._num_channel = num_channel
        self._device = device
        self._comm_list = comm_list
        self._num_channels = specs.num_channels

    @property
    def scale(self) -> float:
        """Вольт на деление."""
        _check_channel_exists(self._num_channel, self._num_channels)
        return float(self._device._ask_parameter(
            self._comm_list.ask_scale.format(channel=self._num_channel)))

    @scale.setter
    def scale(self, scale_V: float):
        _check_channel_exists(self._num_channel, self._num_channels)
        self._device._set_parameter(
            self._comm_list.set_scale.format(channel=self._num_channel, scale_V=scale_V))

    @property
    def offset(self) -> float:
        _check_channel_exists(self._num_channel, self._num_channels)
        return float(self._device._ask_parameter(
            self._comm_list.ask_offset.format(channel=self._num_channel)))

    @offset.setter
    def offset(self, offset_V: float):
        _check_channel_exists(self._num_channel, self._num_channels)
        self._device._set_parameter(
            self._comm_list.set_offset.format(channel=self._num_channel, offset_V=offset_V))

    @property
    def probe(self) -> float:
        """Коэффициент щупа (1, 10, 100...)."""
        _check_channel_exists(self._num_channel, self._num_channels)
        return float(self._device._ask_parameter(
            self._comm_list.ask_probe.format(channel=self._num_channel)))

    @probe.setter
    def probe(self, probe: float):
        _check_channel_exists(self._num_channel, self._num_channels)
        self._device._set_parameter(
            self._comm_list.set_probe.format(channel=self._num_channel, probe=probe))

    @property
    def coupling(self) -> str:
        """'DC' | 'AC' | 'GND'. Задаётся методами dc()/ac()/gnd(), не строкой."""
        _check_channel_exists(self._num_channel, self._num_channels)
        return self._device._ask_parameter(
            self._comm_list.ask_coupling.format(channel=self._num_channel)).strip()

    def dc(self):
        self._set_coupling('DC')

    def ac(self):
        self._set_coupling('AC')

    def gnd(self):
        self._set_coupling('GND')

    def _set_coupling(self, coupling: str):
        _check_channel_exists(self._num_channel, self._num_channels)
        self._device._set_parameter(self._comm_list.set_coupling.format(
            channel=self._num_channel, coupling=coupling))


class MeasChannel:
    """Измерения кнопки MEAS для своего канала + выгрузка сырых данных.

    Каждый параметр измерения — отдельное свойство (как meas.voltage_dc у
    мультиметра), строковых режимов в API нет. Задержки и фазы измеряются
    между двумя каналами — отдельные методы с номером второго канала.

    Выгрузка: get_data() — с экрана (NORMal), get_raw_data() — из памяти
    (RAW, батчами через STARt/STOP, если глубина больше лимита одного запроса).
    """

    def __init__(self, num_channel: int, device: VisaComp, comm_list: CommList,
                 specs: DeviceSpecs):
        self._num_channel = num_channel
        self._device = device
        self._comm_list = comm_list
        self._num_channels = specs.num_channels
        self._wave_batch_points = specs.wave_batch_points

    # --- напряжение ---

    @property
    def vpp(self) -> float:
        return self._measure_item('VPP')

    @property
    def vmax(self) -> float:
        return self._measure_item('VMAX')

    @property
    def vmin(self) -> float:
        return self._measure_item('VMIN')

    @property
    def vtop(self) -> float:
        return self._measure_item('VTOP')

    @property
    def vbase(self) -> float:
        return self._measure_item('VBASe')

    @property
    def vamp(self) -> float:
        return self._measure_item('VAMP')

    @property
    def vavg(self) -> float:
        return self._measure_item('VAVG')

    @property
    def vrms(self) -> float:
        return self._measure_item('VRMS')

    @property
    def pvrms(self) -> float:
        """Периодическое среднеквадратическое напряжение."""
        return self._measure_item('PVRMs')

    @property
    def variance(self) -> float:
        return self._measure_item('VARIance')

    @property
    def vupper(self) -> float:
        return self._measure_item('VUPPer')

    @property
    def vmid(self) -> float:
        return self._measure_item('VMID')

    @property
    def vlower(self) -> float:
        return self._measure_item('VLOWer')

    # --- выбросы (в % от амплитуды) ---

    @property
    def overshoot(self) -> float:
        return self._measure_item('OVERshoot')

    @property
    def preshoot(self) -> float:
        return self._measure_item('PREShoot')

    # --- время и частота ---

    @property
    def period(self) -> float:
        return self._measure_item('PERiod')

    @property
    def frequency(self) -> float:
        return self._measure_item('FREQuency')

    @property
    def rise_time(self) -> float:
        return self._measure_item('RTIMe')

    @property
    def fall_time(self) -> float:
        return self._measure_item('FTIMe')

    @property
    def pwidth(self) -> float:
        """Ширина положительного импульса."""
        return self._measure_item('PWIDth')

    @property
    def nwidth(self) -> float:
        """Ширина отрицательного импульса."""
        return self._measure_item('NWIDth')

    @property
    def pduty(self) -> float:
        return self._measure_item('PDUTy')

    @property
    def nduty(self) -> float:
        return self._measure_item('NDUTy')

    @property
    def tvmax(self) -> float:
        """Время максимума напряжения."""
        return self._measure_item('TVMAX')

    @property
    def tvmin(self) -> float:
        """Время минимума напряжения."""
        return self._measure_item('TVMIN')

    @property
    def pslewrate(self) -> float:
        """Крутизна переднего фронта."""
        return self._measure_item('PSLewrate')

    @property
    def nslewrate(self) -> float:
        """Крутизна заднего фронта."""
        return self._measure_item('NSLewrate')

    # --- площади ---

    @property
    def marea(self) -> float:
        """Площадь формы сигнала в главном времени."""
        return self._measure_item('MARea')

    @property
    def mparea(self) -> float:
        """Площадь формы сигнала в главном и остановленном времени."""
        return self._measure_item('MPARea')

    # --- счётчики (целые) ---

    @property
    def ppulses(self) -> int:
        return self._measure_item('PPULses', return_int=True)

    @property
    def npulses(self) -> int:
        return self._measure_item('NPULses', return_int=True)

    @property
    def pedges(self) -> int:
        return self._measure_item('PEDGes', return_int=True)

    @property
    def nedges(self) -> int:
        return self._measure_item('NEDGes', return_int=True)

    # --- задержки и фазы между двумя каналами ---

    def rrdelay(self, other_channel: int) -> float:
        """Задержка фронт→фронт."""
        return self._measure_item2('RRDelay', other_channel)

    def rfdelay(self, other_channel: int) -> float:
        """Задержка фронт→спад."""
        return self._measure_item2('RFDelay', other_channel)

    def frdelay(self, other_channel: int) -> float:
        """Задержка спад→фронт."""
        return self._measure_item2('FRDelay', other_channel)

    def ffdelay(self, other_channel: int) -> float:
        """Задержка спад→спад."""
        return self._measure_item2('FFDelay', other_channel)

    def rrphase(self, other_channel: int) -> float:
        return self._measure_item2('RRPHase', other_channel)

    def rfphase(self, other_channel: int) -> float:
        return self._measure_item2('RFPHase', other_channel)

    def frphase(self, other_channel: int) -> float:
        return self._measure_item2('FRPHase', other_channel)

    def ffphase(self, other_channel: int) -> float:
        return self._measure_item2('FFPHase', other_channel)

    # --- внутренности ---

    def _measure_item(self, item: str, return_int: bool = False) -> float:
        answer = self._device._ask_parameter(self._comm_list.ask_measure.format(
            item=item, channel=self._num_channel))
        return self._parse_measure(answer, item, return_int)

    def _measure_item2(self, item: str, other_channel: int) -> float:
        _check_channel_exists(other_channel, self._num_channels)
        answer = self._device._ask_parameter(self._comm_list.ask_measure.format(
            item=item, channel=self._num_channel) + f',CHANnel{other_channel}')
        return self._parse_measure(answer, item)

    def _parse_measure(self, answer: str, item: str, return_int: bool = False):
        text = answer.strip()
        try:
            value = int(float(text)) if return_int else float(text)
        except ValueError:
            raise RuntimeError(
                f'Канал {self._num_channel}: {item} вернул не число: {answer!r}'
            ) from None
        return value

    # --- выгрузка сырых данных ---

    def get_data(self) -> tuple[list[float], list[float]]:
        """Осциллограмма с экрана (NORMal) → (времена [с], напряжения [В])."""
        return self._read_wave(mode='NORMal')

    def get_raw_data(self) -> tuple[list[float], list[float]]:
        """Осциллограмма из памяти (RAW) → (времена [с], напряжения [В])."""
        return self._read_wave(mode='RAW')

    def _read_wave(self, mode: str) -> tuple[list[float], list[float]]:
        _check_channel_exists(self._num_channel, self._num_channels)
        comm_list = self._comm_list
        device = self._device
        channel = self._num_channel

        device._set_parameter(comm_list.set_wave_source.format(channel=channel))
        device._set_parameter(comm_list.set_wave_mode.format(mode=mode))
        # BYTE — универсальный формат: 1 байт на точку (для 12-битных DHO
        # тоже допустим, WORD не даёт выигрыша в 8-битном экране).
        device._set_parameter(comm_list.set_wave_format.format(format='BYTE'))
        preamble = self._preamble()

        codes: list[float] = []
        if comm_list.set_wave_start and preamble.points > self._wave_batch_points:
            # Глубина памяти больше лимита одного запроса — читаем блоками.
            # Блоки соседних областей памяти непрерывны (по мануалу).
            start = 1
            while len(codes) < preamble.points:
                stop = min(start + self._wave_batch_points - 1, preamble.points)
                device._set_parameter(comm_list.set_wave_start.format(start=start))
                device._set_parameter(comm_list.set_wave_stop.format(stop=stop))
                payload = self._ask_tmc_block(comm_list.ask_wave_data)
                codes.extend(self._decode(payload, preamble))
                start = stop + 1
        else:
            payload = self._ask_tmc_block(comm_list.ask_wave_data)
            codes = self._decode(payload, preamble)

        codes = codes[:preamble.points]
        voltages = self._codes_to_volts(codes, preamble)
        times = [
            preamble.xorigin + (i - preamble.xreference) * preamble.xincrement
            for i in range(len(codes))
        ]
        return times, voltages

    def _codes_to_volts(self, codes: list[float],
                        preamble: WavePreamble) -> list[float]:
        """Коды -> вольты. Формула Rigol; Keysight 3000A переопределяет
        (voltage = (data - yreference) * yincrement + yorigin)."""
        return [
            (code - preamble.yorigin - preamble.yreference) * preamble.yincrement
            for code in codes
        ]

    def _preamble(self) -> WavePreamble:
        answer = self._device._ask_parameter(self._comm_list.ask_wave_preamble)
        parts = [p.strip() for p in answer.split(',')]
        if len(parts) != 10:
            raise RuntimeError(
                f'PREamble вернул {len(parts)} значений вместо 10: {answer!r} '
                f'(виртуальный прибор? нет соединения?)'
            )
        fmt, typ, points, count = (int(float(p)) for p in parts[:4])
        xinc, xorig, xref, yinc, yorig, yref = (float(p) for p in parts[4:])
        return WavePreamble(fmt, typ, points, count, xinc, xorig, xref,
                            yinc, yorig, yref)

    def _ask_tmc_block(self, command: str) -> bytes:
        """Запрос бинарного TMC-блока.

        query() здесь не годится: байты >127 ломают ascii-декодирование
        pyvisa, поэтому write() + read_raw(). Ретраи — по образцу
        VisaComp._ask_parameter (сброс буфера, без переоткрытия ресурса).
        """
        device = self._device
        if not device._connection:
            device.connect()
            if not device._connection:
                raise RuntimeError(
                    'Нет VISA-сессии: выгрузка осциллограммы недоступна '
                    '(виртуальный прибор?)'
                )
        last_err = None
        for attempt in range(device._max_try_query):
            try:
                device._connection.write(command)
                raw = device._connection.read_raw()
                device.logger.info(
                    f'{device.__class__.__name__}: {command} -> {len(raw)} bytes'
                )
                return self._strip_tmc_header(raw)
            except Exception as e:
                last_err = e
                device.logger.error(
                    f'Wave read attempt {attempt + 1}/{device._max_try_query} '
                    f'failed: {e}'
                )
                device._discard_input_buffer()
                sleep(0.2)
        raise ConnectionError(f'Не удалось прочитать осциллограмму: {last_err}')

    @staticmethod
    def _strip_tmc_header(raw: bytes) -> bytes:
        """Отделяет полезную нагрузку от TMC-заголовка #9NNNNNNNNN."""
        raw = raw.rstrip(b'\r\n')
        if not raw.startswith(b'#'):
            raise RuntimeError(
                f'Прибор вернул не TMC-блок: {raw[:40]!r} '
                f'(виртуальный прибор?)'
            )
        n = int(raw[1:2])                       # длина поля длины (цифра)
        length = int(raw[2:2 + n])              # число байт данных
        return raw[2 + n:2 + n + length]

    @staticmethod
    def _decode(payload: bytes, preamble: WavePreamble) -> list[float]:
        """Байты TMC-блока → коды точек (без пересчёта в вольты).

        BYTE — 1 байт на точку (0..255); WORD — 2 байта big-endian
        (0..0x3FFF, 14-битный код ЦАП).
        """
        if preamble.format == 0:                # BYTE
            return list(payload)
        if preamble.format == 1:                # WORD
            size = len(payload) // 2 * 2
            return [
                (payload[i] << 8) | payload[i + 1]
                for i in range(0, size, 2)
            ]
        raise RuntimeError(
            f'Формат осциллограммы {preamble.format} не поддерживается '
            f'(только BYTE=0 / WORD=1)'
        )


class Trigger:
    """Краевой триггер. Тип фронта задаётся методами rise()/fall()/both(),
    строковых режимов в API нет."""

    def __init__(self, device: VisaComp, comm_list: CommList):
        self._device = device
        self._comm_list = comm_list

    @property
    def channel(self) -> int:
        answer = self._device._ask_parameter(self._comm_list.ask_trigger_channel)
        m = re.search(r'(\d+)', answer)
        if not m:
            raise RuntimeError(f'Триггер вернул неизвестный источник: {answer!r}')
        return int(m.group(1))

    @channel.setter
    def channel(self, num_channel: int):
        self._device._set_parameter(
            self._comm_list.set_trigger_channel.format(channel=num_channel))

    @property
    def level(self) -> float:
        return float(self._device._ask_parameter(self._comm_list.ask_trigger_level))

    @level.setter
    def level(self, level_V: float):
        self._device._set_parameter(
            self._comm_list.set_trigger_level.format(level_V=level_V))

    def rise(self):
        """Триггер по переднему фронту."""
        self._device._set_parameter(self._comm_list.set_trigger_rise)

    def fall(self):
        """Триггер по заднему фронту."""
        self._device._set_parameter(self._comm_list.set_trigger_fall)

    def both(self):
        """Триггер по любому фронту (alternating)."""
        self._device._set_parameter(self._comm_list.set_trigger_both)

    @property
    def status(self) -> str:
        """'TD' | 'WAIT' | 'RUN' | 'AUTO' | 'STOP'."""
        return self._device._ask_parameter(self._comm_list.ask_trigger_status).strip()

    def force(self):
        """Принудительный запуск сбора без ожидания триггера."""
        self._device._set_parameter(self._comm_list.force_trigger)


class Timebase:
    """Горизонтальная развёртка (общая для всех каналов)."""

    def __init__(self, device: VisaComp, comm_list: CommList):
        self._device = device
        self._comm_list = comm_list

    @property
    def scale(self) -> float:
        """Секунд на деление."""
        return float(self._device._ask_parameter(self._comm_list.ask_timebase_scale))

    @scale.setter
    def scale(self, scale_s: float):
        self._device._set_parameter(
            self._comm_list.set_timebase_scale.format(scale_s=scale_s))

    @property
    def offset(self) -> float:
        return float(self._device._ask_parameter(self._comm_list.ask_timebase_offset))

    @offset.setter
    def offset(self, offset_s: float):
        self._device._set_parameter(
            self._comm_list.set_timebase_offset.format(offset_s=offset_s))


class Channel:
    def __init__(self, num_channel: int, device: VisaComp, comm_list: CommList,
                 specs: DeviceSpecs):
        self.num_channel = num_channel
        self._num_channels = specs.num_channels
        self._device = device
        self._comm_list = comm_list
        self.set = SetChannel(num_channel, device, comm_list, specs)
        self.meas = MeasChannel(num_channel, device, comm_list, specs)

    def on(self):
        """Включает отображение канала."""
        _check_channel_exists(self.num_channel, self._num_channels)
        self._device._set_parameter(self._comm_list.set_display.format(
            channel=self.num_channel, state='ON'))

    def off(self):
        """Выключает отображение канала."""
        _check_channel_exists(self.num_channel, self._num_channels)
        self._device._set_parameter(self._comm_list.set_display.format(
            channel=self.num_channel, state='OFF'))


class BaseOscilloscope(VisaComp):
    """Базовый осциллограф.

    Наследник задаёт только comm_list/specs конкретного прибора; вся логика
    (каналы, триггер, развёртка, измерения, выгрузка данных) — здесь.
    """

    def __init__(self, port: str, comm_list: CommList, specs: DeviceSpecs,
                 channel_cls: type[Channel] = Channel):
        super().__init__(port)
        self._comm_list = comm_list
        self._specs = specs

        # Каналы создаются явными атрибутами, а не в цикле: только явные
        # атрибуты автодополняются IDE (scope.channel_1.meas.vpp). Поэтому у
        # приборов с меньшим числом каналов channel_3/channel_4 существуют,
        # но при обращении падают с понятной ошибкой (_check_channel_exists).
        self.channel_1 = channel_cls(num_channel=1, device=self, comm_list=comm_list, specs=specs)
        self.channel_2 = channel_cls(num_channel=2, device=self, comm_list=comm_list, specs=specs)
        self.channel_3 = channel_cls(num_channel=3, device=self, comm_list=comm_list, specs=specs)
        self.channel_4 = channel_cls(num_channel=4, device=self, comm_list=comm_list, specs=specs)
        # В channels — только реально существующие каналы прибора.
        self.channels: tuple[Channel] = (
            self.channel_1, self.channel_2, self.channel_3, self.channel_4,
        )[:specs.num_channels]

        self.set = Timebase(self, comm_list)          # горизонтальная развёртка
        self.trigger = Trigger(self, comm_list)

    # Управление сбором — через self._set_parameter, а не
    # self._device._set_parameter: у осциллографа «device» — он сам.

    def run(self):
        """Запускает сбор (режим Run)."""
        self._set_parameter(self._comm_list.run)

    def stop(self):
        """Останавливает сбор (режим Stop)."""
        self._set_parameter(self._comm_list.stop)

    def single(self):
        """Переводит в режим одиночного запуска."""
        self._set_parameter(self._comm_list.single)

    def autoscale(self):
        """Автонастройка всех каналов (кнопка AUTO)."""
        self._set_parameter(self._comm_list.autoscale)
