"""Железный тест all_off на DP832A (включает питание — требует подтверждения).

Запуск (одна постоянная команда, без -I — иначе подхватится старая
версия из site-packages вместо рабочей копии):
    python -m lib_visa.power_supply.power_supply_test_hardware
"""
from .dp832a import DP832A

if __name__ == '__main__':
    import logging
    logging.basicConfig(level=logging.INFO)

    with DP832A('USB0::0x1AB1::0x0E11::DP8B262201226::INSTR') as ps:
        ps.set_all_channels([1.0, 2.0, 3.3], [0.1, 0.1, 0.1])
        for ch in ps.channels:
            ch.on()
        ps.all_off()
        print('после all_off():', [ch.state for ch in ps.channels])

        for ch in ps.channels:
            ch.on()
        ps.all_off(order=(3, 1, 2))
        print('после all_off(order=(3, 1, 2)):', [ch.state for ch in ps.channels])
