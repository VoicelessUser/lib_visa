"""Anritsu MG3710A — векторный генератор сигналов (до 2 ВЧ-выходов).

SCPI по manuals/Anritsu_MG3710A_OperationManual.pdf (SCPI-приложение,
режим SCPI; таблица совместимости с MG364xA — прил. J):
  * частота CW — [:SOURce[1]|2]:FREQuency[:CW|:FIXed] <freq>;
  * уровень    — [:SOURce[1]|2]:POWer[:LEVel][:IMMediate][:AMPLitude] <ampl>
    (единицы по умолчанию дБм, :UNIT:POW);
  * ВЧ-выход   — :OUTPut[1]|2[:STATe] <boolean>;
  * модуляция  — :OUTPut[1]|2:MODulation[:STATe] <boolean> (включает
    сформированную модуляцию, сама модуляция настраивается панелью/опциями).
Свип/лист-режимы и IQ-модуляция в эту версию не входят.
"""

from ..base_classes import VisaComp


class AnritsuMG3710A(VisaComp):
    """Генератор Anritsu MG3710A."""

    _default_timeout = 5000

    def __init__(self, port: str = '', channel: int = 1):
        super().__init__(port)
        if channel not in (1, 2):
            raise ValueError(
                f'У MG3710A выходы 1 и 2 (второй — опция), задан {channel}')
        self._channel = channel

    # --- ВЧ-выход ---

    def on(self):
        self._set_parameter(f':OUTP{self._channel} ON')

    def off(self):
        self._set_parameter(f':OUTP{self._channel} OFF')

    @property
    def state(self) -> bool:
        answer = self._ask_parameter(f':OUTP{self._channel}?').strip()
        return answer in ('1', 'ON')

    def modulation_on(self):
        """Включает выход модуляции."""
        self._set_parameter(f':OUTP{self._channel}:MOD ON')

    def modulation_off(self):
        self._set_parameter(f':OUTP{self._channel}:MOD OFF')

    @property
    def modulation_state(self) -> bool:
        answer = self._ask_parameter(
            f':OUTP{self._channel}:MOD?').strip()
        return answer in ('1', 'ON')

    # --- частота (нормальный режим, CW) ---

    @property
    def frequency(self) -> float:
        """Частота CW, Гц."""
        return float(self._ask_parameter(f':SOUR{self._channel}:FREQ?'))

    @frequency.setter
    def frequency(self, freq_hz: float):
        self._set_parameter(f':SOUR{self._channel}:FREQ {freq_hz}')

    # --- уровень ---

    @property
    def power(self) -> float:
        """Уровень выходной мощности, дБм."""
        return float(self._ask_parameter(f':SOUR{self._channel}:POW?'))

    @power.setter
    def power(self, power_dbm: float):
        self._set_parameter(f':SOUR{self._channel}:POW {power_dbm}')


if __name__ == '__main__':
    sg = AnritsuMG3710A('GPIB0::8::INSTR')  # подставить адрес
    with sg:
        # спросил -> установил -> спросил опять
        print('freq =', sg.frequency, 'Гц')
        sg.frequency = 2.5e9
        print('freq =', sg.frequency, 'Гц')

        print('pow  =', sg.power, 'дБм')
        sg.power = -10
        print('pow  =', sg.power, 'дБм')

        sg.off()
        sg.on()
        print('выход =', sg.state)
        sg.off()
        print('выход =', sg.state)
