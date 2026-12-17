"""Безприборный тест MG3710A: виртуальный генератор.

Запуск (без железа, безопасен для автозапуска):
    python -m lib_visa.signal_generator.signal_generator_test
"""

from .anritsu_mg3710a import AnritsuMG3710A
from ..base_classes.visa_comp_test import VisaCompTest, TEST_FLOAT_PORT


class SignalGeneratorTest(AnritsuMG3710A, VisaCompTest):
    """Виртуальный MG3710A: любой запрос отвечает float около 2.5."""


if __name__ == '__main__':
    import logging
    logging.basicConfig(level=logging.INFO)

    with SignalGeneratorTest(TEST_FLOAT_PORT) as sg:
        print('freq =', sg.frequency, 'Гц')
        sg.frequency = 2.5e9
        print('pow  =', sg.power, 'дБм')
        sg.power = -10
        sg.modulation_on()
        print('mod  =', sg.modulation_state)
        sg.modulation_off()
        sg.on()
        print('выход =', sg.state)
        sg.off()
    print('все проверки пройдены')
