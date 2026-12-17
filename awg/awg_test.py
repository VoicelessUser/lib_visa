"""Безприборный тест 81180A: виртуальный генератор.

Запуск (без железа, безопасен для автозапуска):
    python -m lib_visa.awg.awg_test
"""

from .keysight_81180a import Keysight81180A
from ..base_classes.visa_comp_test import VisaCompTest, TEST_FLOAT_PORT


class AwgTest(Keysight81180A, VisaCompTest):
    """Виртуальный 81180A: любой запрос отвечает float около 2.5."""


if __name__ == '__main__':
    import logging
    logging.basicConfig(level=logging.INFO)

    with AwgTest(TEST_FLOAT_PORT) as awg:
        print('channel:', awg.ask_channel())
        awg.select_channel(2)
        print('shape   =', awg.shape)
        awg.shape = 'SINusoid'
        print('freq    =', awg.frequency, 'Гц')
        awg.frequency = 1e6
        awg.sample_rate = 1e9
        print('ampl    =', awg.amplitude, 'В')
        awg.amplitude = 0.5
        awg.offset = 0.0
        awg.coupling_dc()
        awg.on()
        print('выход   =', awg.state)
        awg.off()
    print('все проверки пройдены')
