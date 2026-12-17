"""Keysight 81180A — функциональный/арбитражный генератор (2 канала).

SCPI по manuals/Keysight_81180A_UsersGuide.pdf (глава Device Messages):
  * канал выбирается :INSTrument{CH1|CH2|1|2}, после *RST активен CH1;
  * форма стандартного сигнала — :FUNCtion:SHAPe (в режиме MODE FIXed):
    SINusoid|TRIangle|SQUare|RAMP|SINC|GAUSsian|EXPonential|NOISe|DC;
  * частота формы — :FREQuency; частота дискретизации — :FREQuency:RASTer;
  * амплитуда — :VOLTage (DC-выходной тракт, значение на нагрузку 50 Ом;
    |offset + amplitude/2| не должен выходить за окно напряжения);
  * смещение — :VOLTage:OFFSet; связь выхода — :OUTPut:COUPling{DC|DAC|AC};
  * выход — :OUTPut{ON|OFF}.
Загрузка произвольных волн (MODE USER/SEQuence) в эту версию не входит.
"""

from ..base_classes import VisaComp

# Формы стандартных сигналов (:FUNCtion:SHAPe).
SHAPES = ('SINusoid', 'TRIangle', 'SQUare', 'RAMP', 'SINC',
          'GAUSsian', 'EXPonential', 'NOISe', 'DC')


class Keysight81180A(VisaComp):
    """Генератор Keysight 81180A."""

    def __init__(self, port: str = '', channel: int = 1):
        super().__init__(port)
        if channel not in (1, 2):
            raise ValueError(f'У 81180A два канала, задан {channel}')
        self._channel = channel

    # --- канал ---

    def select_channel(self, channel: int):
        """Выбирает активный канал (:INSTrument), к которому идут команды."""
        if channel not in (1, 2):
            raise ValueError(f'У 81180A два канала, задан {channel}')
        self._channel = channel
        self._set_parameter(f':INST {channel}')

    def ask_channel(self) -> int:
        return int(float(self._ask_parameter(':INST?')))

    # --- выход ---

    def on(self):
        self._set_parameter(':OUTP ON')

    def off(self):
        self._set_parameter(':OUTP OFF')

    @property
    def state(self) -> bool:
        answer = self._ask_parameter(':OUTP?').strip()
        return answer in ('1', 'ON')

    # --- форма сигнала ---

    @property
    def shape(self) -> str:
        """Форма стандартного сигнала: SINusoid, SQUare, TRIangle, RAMP,
        SINC, GAUSsian, EXPonential, NOISe, DC."""
        return self._ask_parameter(':FUNC:SHAP?').strip()

    @shape.setter
    def shape(self, shape: str):
        self._set_parameter(f':FUNC:SHAP {shape}')

    # --- частоты ---

    @property
    def frequency(self) -> float:
        """Частота формы сигнала, Гц."""
        return float(self._ask_parameter(':FREQ?'))

    @frequency.setter
    def frequency(self, freq_hz: float):
        self._set_parameter(f':FREQ {freq_hz}')

    @property
    def sample_rate(self) -> float:
        """Частота дискретизации (sample clock), Гц."""
        return float(self._ask_parameter(':FREQ:RAST?'))

    @sample_rate.setter
    def sample_rate(self, sclk_hz: float):
        self._set_parameter(f':FREQ:RAST {sclk_hz}')

    # --- амплитуда и смещение ---

    @property
    def amplitude(self) -> float:
        """Амплитуда (DC-тракт, на нагрузку 50 Ом), В."""
        return float(self._ask_parameter(':VOLT?'))

    @amplitude.setter
    def amplitude(self, volt_V: float):
        self._set_parameter(f':VOLT {volt_V}')

    @property
    def offset(self) -> float:
        """Смещение нуля, В."""
        return float(self._ask_parameter(':VOLT:OFFS?'))

    @offset.setter
    def offset(self, offset_V: float):
        self._set_parameter(f':VOLT:OFFS {offset_V}')

    # --- связь выхода ---

    def coupling_dc(self):
        self._set_parameter(':OUTP:COUP DC')

    def coupling_dac(self):
        self._set_parameter(':OUTP:COUP DAC')

    def coupling_ac(self):
        self._set_parameter(':OUTP:COUP AC')


if __name__ == '__main__':
    awg = Keysight81180A('TCPIP0::192.168.0.12::inst0::INSTR')  # подставить адрес
    with awg:
        # спросил -> установил -> спросил опять
        print('shape    =', awg.shape)
        awg.shape = 'SQUare'
        print('shape    =', awg.shape)

        print('freq     =', awg.frequency, 'Гц')
        awg.frequency = 1e6
        print('freq     =', awg.frequency, 'Гц')

        print('ampl     =', awg.amplitude, 'В')
        awg.amplitude = 0.5
        print('ampl     =', awg.amplitude, 'В')

        print('offset   =', awg.offset, 'В')
        awg.offset = 0.0
        print('offset   =', awg.offset, 'В')

        awg.on()
        print('выход    =', awg.state)
        awg.off()
        print('выход    =', awg.state)
