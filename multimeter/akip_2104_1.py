"""АКИП-2104/1 — OEM-версия VERDO MB2100 (серия MB2105/2106/2107).

SCPI-профиль по руководству manuals/Руководство по эксплуатации
VERDO MB2100.docx (Приложение А):
  * MEAS:<функция>? — выбирает функцию, запускает измерение и возвращает
    результат одним запросом (режим задаёт сама команда, CONF не нужен);
  * CONFigure?      — возвращает строку вида "DCV, 1.00000000E+00,
    1.00000000E-04" (функция, диапазон, разрешение);
  * READ?           — чтение в текущей конфигурации (пара CONFigure + READ?);
  * диапазон можно задать параметром: MEAS:VOLT:DC? 100
    (VOLT DC: 100m|1|10|100|1000; CURR: 100u|1m|10m|100m|1|3|10).
"""

from .base_multimeter import BaseMultimeter, CommList, Measurement

# MEAS? сам переводит прибор в нужный режим, поэтому config/mode_id пустые
# (как у DM3068). Триггер по умолчанию IMM, 1 отсчёт — setup не требуется.
CommList_AKIP2104_1 = CommList(
    voltage_dc=Measurement(read='MEAS:VOLT:DC?'),
    voltage_ac=Measurement(read='MEAS:VOLT:AC?'),
    current_dc=Measurement(read='MEAS:CURR:DC?'),
    current_ac=Measurement(read='MEAS:CURR:AC?'),
    resistance=Measurement(read='MEAS:RES?'),
    frequency=Measurement(read='MEAS:FREQ?'),
    capacitance=Measurement(read='MEAS:CAP?'),
    continuity=Measurement(read='MEAS:CONT?'),
    diode=Measurement(read='MEAS:DIOD?'),
    temperature=Measurement(read='MEAS:TEMP?'),
)


class AKIP2104_1(BaseMultimeter):
    """АКИП-2104/1 (OEM VERDO MB2100: MB2105 — 5½, MB2106/2107 — 6½)."""

    _comm_list = CommList_AKIP2104_1
    # 6½ разрядов на 10 PLC: чтение с автодиапазоном может идти дольше 2 с.
    _default_timeout = 10000


# «Родные» имена VERDO той же серии — SCPI общий.
VERDOMB2105 = AKIP2104_1
VERDOMB2106 = AKIP2104_1
VERDOMB2107 = AKIP2104_1


if __name__ == '__main__':
    multik = AKIP2104_1('USB0::0x...')  # подставить адрес прибора
    with multik:
        print('CONF? =', multik._ask_parameter('CONF?'))
        # спросил -> установил -> спросил опять (отсчётов на триггер)
        print('TRIG:COUN =', multik._ask_parameter('TRIG:COUN?'))
        multik._set_parameter('TRIG:COUN 10')
        print('TRIG:COUN =', multik._ask_parameter('TRIG:COUN?'))
        multik._set_parameter('TRIG:COUN 1')  # вернуть как было
        print('Udc =', multik.meas.voltage_dc, 'В')
        print('R   =', multik.meas.resistance, 'Ом')
