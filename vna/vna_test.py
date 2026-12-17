"""Безприборный тест PNA: виртуальный прибор.

Запуск (без железа, безопасен для автозапуска):
    python -m lib_visa.vna.vna_test
"""

from .keysight_pna import PNA
from ..base_classes.visa_comp_test import VisaCompTest, TEST_FLOAT_PORT


class PnaTest(PNA, VisaCompTest):
    """Виртуальный PNA: любой запрос отвечает float около 2.5.

    measurements()/read_fdata()/read_sdata() на виртуальном приборе
    бросят ValueError: ответ не каталог и не список данных.
    """


if __name__ == '__main__':
    import logging
    logging.basicConfig(level=logging.INFO)

    with PnaTest(TEST_FLOAT_PORT) as vna:
        # спросил -> установил -> спросил опять
        print('start =', vna.freq_start, 'Гц')
        vna.freq_start = 1e9
        print('start =', vna.freq_start, 'Гц')
        print('stop  =', vna.freq_stop, 'Гц')
        vna.freq_stop = 2e9
        print('stop  =', vna.freq_stop, 'Гц')
        print('IFBW  =', vna.ifbw, 'Гц')
        vna.ifbw = 1000
        print('IFBW  =', vna.ifbw, 'Гц')
        print('power =', vna.power, 'дБм')
        vna.power = 0
        print('power =', vna.power, 'дБм')
        print('format =', vna.ask_format())
        vna.set_format('MLOG')
        print('format =', vna.ask_format())
        vna.single_sweep()
    print('все проверки пройдены')
