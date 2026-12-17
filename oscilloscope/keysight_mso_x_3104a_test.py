"""Безприборный тест MSO-X 3104A: виртуальный прибор + чистые проверки.

Запуск (без железа, безопасен для автозапуска):
    python -m lib_visa.oscilloscope.keysight_mso_x_3104a_test
"""

from .keysight_mso_x_3104a import MSOX3104A, MSOXMeasChannel, _ITEMS_3000A
from .base_oscilloscope import WavePreamble
from ..base_classes.visa_comp_test import VisaCompTest, TEST_FLOAT_PORT


class MSOX3104ATest(MSOX3104A, VisaCompTest):
    """Виртуальный MSO-X 3104A: любой запрос отвечает float около 2.5.

    get_data/get_raw_data бросят RuntimeError (preamble не 10 полей) —
    это ожидаемое поведение на виртуальном приборе.
    """


def test_decode_signed_bytes():
    """BYTE-байты 3000A знаковые: 200 -> -56, 100 -> 100."""
    preamble = WavePreamble(0, 0, 4, 1, 1e-6, 0.0, 0.0, 0.01, 0.0, 0.0)
    codes = MSOXMeasChannel._decode(bytes([200, 100, 0, 255]), preamble)
    assert codes == [-56, 100, 0, -1], codes
    print('decode signed bytes: ok', codes)


def test_token_map():
    """Rigol-токены переводятся в пункты :MEASure 3000A."""
    assert _ITEMS_3000A['RTIMe'] == 'RISetime'
    assert _ITEMS_3000A['VAMP'] == 'VAMPlitude'
    assert _ITEMS_3000A['RRDelay'] == 'DELay'
    assert 'PSLewrate' not in _ITEMS_3000A
    print('token map: ok')


def test_api_offline():
    """Полный API каналов/триггера/развёртки на виртуальном приборе."""
    with MSOX3104ATest(TEST_FLOAT_PORT) as scope:
        scope.channel_1.on()
        scope.channel_1.set.scale = 0.05
        scope.channel_1.set.ac()
        scope.set.scale = 1e-3
        scope.trigger.channel = 1
        scope.trigger.level = 0.3
        scope.trigger.rise()
        scope.run()
        print('CH1 Vpp:', scope.channel_1.meas.vpp)
        print('CH1 freq:', scope.channel_1.meas.frequency)
        try:
            _ = scope.trigger.status
            raise AssertionError('status должен быть NotImplementedError')
        except NotImplementedError:
            print('trigger status: NotImplementedError ok')
        scope.stop()


if __name__ == '__main__':
    test_decode_signed_bytes()
    test_token_map()
    test_api_offline()
    print('все проверки пройдены')
