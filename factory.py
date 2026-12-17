"""Единая фабрика приборов: имя + адрес -> экземпляр прибора.

    from lib_visa import get_device

    ps = get_device('DP832A', 'USB0::0x1AB1::0x0E11::DP8B262201226::INSTR')
    ps = get_device('PowerSupplyTest', 'test')   # виртуальный прибор

Имя нечувствительно к регистру. Неизвестное имя бросает ValueError
со списком доступных.
"""

from .power_supply import DP832A, NGE100, AKIP1143, TH6400, PowerSupplyTest
from .multimeter import (
    DM3068, AKIP2101, AKIP2104_1, VERDOMB2106, VERDOMB2107, SDM3045X,
    MultimeterTest,
)
from .source_meter import Keithley2461, B2962A, SourceMeterTest
from .load import DL3021A, PEL500, LoadTest
from .lcr import E4980, LcrTest
from .oscilloscope import MSO5000, MSO5204, MSOX3104A, OscilloscopeTest
from .vna import ZNB20, PNA, PnaTest
from .awg import Keysight81180A, AwgTest
from .signal_generator import AnritsuMG3710A, SignalGeneratorTest

_DEVICES = {
    # Источники питания
    'DP832A': DP832A,
    'DP832': DP832A,
    'NGE100': NGE100,
    'AKIP1143': AKIP1143,
    'TH6400': TH6400,
    'POWERSUPPLYTEST': PowerSupplyTest,

    # Мультиметры
    'DM3068': DM3068,
    'AKIP2101': AKIP2101,
    'SDM3045X': SDM3045X,
    'SDM3045': SDM3045X,
    'AKIP2104_1': AKIP2104_1,
    'AKIP2104/1': AKIP2104_1,
    'AKIP 2104/1': AKIP2104_1,
    'VERDOMB2106': VERDOMB2106,
    'VERDOMB2107': VERDOMB2107,
    'MB2106': VERDOMB2106,
    'MB2107': VERDOMB2107,
    'MULTIMETERTEST': MultimeterTest,

    # Сорсметры
    'KEITHLEY2461': Keithley2461,
    'KEITHLEY 2461': Keithley2461,
    '2461': Keithley2461,
    'B2962A': B2962A,
    'B2962': B2962A,
    'SOURCEMETERTEST': SourceMeterTest,

    # Электронные нагрузки
    'DL3021A': DL3021A,
    'PEL500': PEL500,
    'LOADTEST': LoadTest,

    # LCR-метры
    'E4980': E4980,
    'LCRTEST': LcrTest,

    # Осциллографы
    'MSO5000': MSO5000,
    'MSO5204': MSO5204,
    'MSOX3104A': MSOX3104A,
    'DSOX3104A': MSOX3104A,
    'OSCILLOSCOPETEST': OscilloscopeTest,

    # Анализаторы цепей
    'ZNB20': ZNB20,
    'PNA': PNA,
    'N5224A': PNA,
    'PNATEST': PnaTest,

    # Генераторы
    'KEYSIGHT81180A': Keysight81180A,
    '81180A': Keysight81180A,
    'AWGTEST': AwgTest,
    'ANRITSUMG3710A': AnritsuMG3710A,
    'MG3710A': AnritsuMG3710A,
    'SIGNALGENERATORTEST': SignalGeneratorTest,
}


def get_device(name: str, port: str):
    """Возвращает экземпляр прибора по имени модели и адресу порта.

    get_device('DP832A', 'USB0::...')  — реальный прибор
    get_device('PowerSupplyTest', 'test')  — виртуальный тестовый прибор
    """
    key = name.strip().upper()
    try:
        device_cls = _DEVICES[key]
    except KeyError:
        raise ValueError(
            f"Unknown device '{name}'. Available: {sorted(_DEVICES)}"
        ) from None
    return device_cls(port)
