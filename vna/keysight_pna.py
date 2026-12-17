"""Keysight PNA N5224A (серия PNA N52xx).

SCPI по справочнику PNA (manuals/Keysight_PNA_Programming_SCPI.pdf).
Каноничная схема замера (как у ZNB20): поменяли настройки ->
single_sweep() (INIT:CONT OFF + INIT:IMM;*OPC?) -> read_fdata().

Команды канала идут с номером канала ({channel}); измерение, которое
читается DATA?, выбирается select_measurement().
"""

from ..base_classes import VisaComp
from dataclasses import dataclass


@dataclass
class PNACommands:
    """SCPI-команды PNA ({channel} подставляется при вызове)."""

    FREQ_START: str = ":SENS{channel}:FREQ:STAR {freq_hz}"
    FREQ_STOP: str = ":SENS{channel}:FREQ:STOP {freq_hz}"
    ASK_FREQ_START: str = ":SENS{channel}:FREQ:STAR?"
    ASK_FREQ_STOP: str = ":SENS{channel}:FREQ:STOP?"

    SWEEP_POINTS: str = ":SENS{channel}:SWE:POIN {points}"
    ASK_SWEEP_POINTS: str = ":SENS{channel}:SWE:POIN?"

    IFBW: str = ":SENS{channel}:BAND {ifbw_hz}"
    ASK_IFBW: str = ":SENS{channel}:BAND?"

    POWER: str = ":SOUR{channel}:POW {power_dbm}"
    ASK_POWER: str = ":SOUR{channel}:POW?"

    RF_ON: str = ":OUTP ON"
    RF_OFF: str = ":OUTP OFF"

    # измерения (параметры трасс: S11, S21, S12, S22, ...)
    MEAS_CATALOG: str = ":CALC{channel}:PAR:CAT?"
    MEAS_CREATE: str = ":CALC{channel}:PAR:DEF:EXT '{name}','{param}'"
    MEAS_DELETE: str = ":CALC{channel}:PAR:DEL '{name}'"
    MEAS_SELECT: str = ":CALC{channel}:PAR:SEL '{name}'"

    FORMAT: str = ":CALC{channel}:FORM {format}"
    ASK_FORMAT: str = ":CALC{channel}:FORM?"

    # данные выбранного измерения
    READ_FDATA: str = ":CALC{channel}:DATA? FDATA"
    READ_SDATA: str = ":CALC{channel}:DATA? SDATA"
    READ_XVALUES: str = ":CALC{channel}:X:VAL?"

    # одиночный свип: непрерывный режим off, один свип, ждать *OPC
    INIT_CONT_OFF: str = ":INIT{channel}:CONT OFF"
    INIT_IMM: str = ":INIT{channel}:IMM"

    ERRORS: str = ":SYST:ERR?"


def _parse_floats(answer: str) -> list[float]:
    """Ответ PNA со списком через запятую -> список float."""
    return [float(p) for p in answer.strip().split(',') if p.strip()]


class PNA(VisaComp):
    """Анализатор цепей Keysight PNA (N52xx)."""

    # INIT:IMM;*OPC? ждёт конец свипа: на узкой ПЧ он заметно дольше 2 с
    _default_timeout = 30000

    def __init__(self, port: str = '', channel: int = 1):
        super().__init__(port)
        self._comlist = PNACommands()
        self._channel = channel

    # --- служебное ---

    def drain_errors(self) -> list[str]:
        """Вычитывает очередь ошибок прибора (код 0 = нет ошибок)."""
        c = self._comlist
        errors = []
        for _ in range(100):
            answer = self._ask_parameter(c.ERRORS).strip().strip('"')
            code = answer.split(',')[0].strip()
            if code == '0':
                break
            errors.append(answer)
        return errors

    # --- частота и развёртка ---

    @property
    def freq_start(self) -> float:
        return float(self._ask_parameter(
            self._comlist.ASK_FREQ_START.format(channel=self._channel)))

    @freq_start.setter
    def freq_start(self, freq_hz: float):
        self._set_parameter(self._comlist.FREQ_START.format(
            channel=self._channel, freq_hz=freq_hz))

    @property
    def freq_stop(self) -> float:
        return float(self._ask_parameter(
            self._comlist.ASK_FREQ_STOP.format(channel=self._channel)))

    @freq_stop.setter
    def freq_stop(self, freq_hz: float):
        self._set_parameter(self._comlist.FREQ_STOP.format(
            channel=self._channel, freq_hz=freq_hz))

    @property
    def points(self) -> int:
        return int(float(self._ask_parameter(
            self._comlist.ASK_SWEEP_POINTS.format(channel=self._channel))))

    @points.setter
    def points(self, points: int):
        self._set_parameter(self._comlist.SWEEP_POINTS.format(
            channel=self._channel, points=points))

    @property
    def ifbw(self) -> float:
        """Полоса ПЧ (разрешение по шуму), Гц."""
        return float(self._ask_parameter(
            self._comlist.ASK_IFBW.format(channel=self._channel)))

    @ifbw.setter
    def ifbw(self, ifbw_hz: float):
        self._set_parameter(self._comlist.IFBW.format(
            channel=self._channel, ifbw_hz=ifbw_hz))

    @property
    def power(self) -> float:
        """Мощность источника канала, дБм."""
        return float(self._ask_parameter(
            self._comlist.ASK_POWER.format(channel=self._channel)))

    @power.setter
    def power(self, power_dbm: float):
        self._set_parameter(self._comlist.POWER.format(
            channel=self._channel, power_dbm=power_dbm))

    def rf_on(self):
        """Включает ВЧ-излучение."""
        self._set_parameter(self._comlist.RF_ON)

    def rf_off(self):
        """Выключает ВЧ-излучение."""
        self._set_parameter(self._comlist.RF_OFF)

    # --- измерения ---

    def measurements(self) -> list[tuple[str, str]]:
        """Список измерений канала: [(имя, параметр), ...].

        PAR:CAT? возвращает пары "имя,параметр,имя,параметр..." без счётчика.
        """
        answer = self._ask_parameter(
            self._comlist.MEAS_CATALOG.format(channel=self._channel))
        fields = [f.strip().strip("'\"") for f in answer.split(',')]
        fields = [f for f in fields if f]
        return [(fields[i], fields[i + 1]) for i in range(0, len(fields) - 1, 2)]

    def create_measurement(self, name: str, param: str):
        """Создаёт измерение (напр. name='MyS21', param='S21')."""
        self._set_parameter(self._comlist.MEAS_CREATE.format(
            channel=self._channel, name=name, param=param))

    def delete_measurement(self, name: str):
        self._set_parameter(self._comlist.MEAS_DELETE.format(
            channel=self._channel, name=name))

    def select_measurement(self, name: str):
        """Выбирает измерение: DATA?/FORM? идут к нему."""
        self._set_parameter(self._comlist.MEAS_SELECT.format(
            channel=self._channel, name=name))

    # --- формат и данные ---

    def set_format(self, format: str):
        """Формат вывода: MLOG (дБ), PHASe, SMITh, SWR, MLINear..."""
        self._set_parameter(self._comlist.FORMAT.format(
            channel=self._channel, format=format))

    def ask_format(self) -> str:
        return self._ask_parameter(
            self._comlist.ASK_FORMAT.format(channel=self._channel)).strip()

    def read_xvalues(self) -> list[float]:
        """Ось X выбранного измерения (частоты точек, Гц)."""
        return _parse_floats(self._ask_parameter(
            self._comlist.READ_XVALUES.format(channel=self._channel)))

    def read_fdata(self) -> list[float]:
        """Форматированные данные выбранного измерения (в единицах FORM)."""
        return _parse_floats(self._ask_parameter(
            self._comlist.READ_FDATA.format(channel=self._channel)))

    def read_sdata(self) -> list[complex]:
        """Сырые комплексные S-данные: пары (re, im) -> list[complex]."""
        values = _parse_floats(self._ask_parameter(
            self._comlist.READ_SDATA.format(channel=self._channel)))
        return [
            complex(values[i], values[i + 1]) for i in range(0, len(values), 2)
        ]

    # --- триггер ---

    def single_sweep(self):
        """Один свип с ожиданием конца (каноничная схема: поменяли ->
        single_sweep() -> read_fdata())."""
        c = self._comlist
        self._set_parameter(c.INIT_CONT_OFF.format(channel=self._channel))
        self._ask_parameter(c.INIT_IMM.format(channel=self._channel) + ';*OPC?')


if __name__ == '__main__':
    vna = PNA('TCPIP0::192.168.0.11::inst0::INSTR')  # подставить адрес
    with vna:
        # спросил -> установил -> спросил опять
        print('start =', vna.freq_start, 'Гц')
        vna.freq_start = 1e9
        print('start =', vna.freq_start, 'Гц')

        print('stop =', vna.freq_stop, 'Гц')
        vna.freq_stop = 2e9
        print('stop =', vna.freq_stop, 'Гц')

        print('IFBW =', vna.ifbw, 'Гц')
        vna.ifbw = 1000
        print('IFBW =', vna.ifbw, 'Гц')

        print('power =', vna.power, 'дБм')
        vna.power = 0
        print('power =', vna.power, 'дБм')

        print('измерения:', vna.measurements())
        vna.create_measurement('MyS21', 'S21')
        vna.select_measurement('MyS21')
        print('format =', vna.ask_format())
        vna.set_format('MLOG')
        print('format =', vna.ask_format())

        vna.single_sweep()
        data = vna.read_fdata()
        print(f'точек {len(data)}: {data[0]} .. {data[-1]} дБ')
        print('ошибки:', vna.drain_errors())
