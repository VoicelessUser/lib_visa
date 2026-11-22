# Rigol осциллографы — SCPI дайджесты (для написания драйверов lib_visa)

Сжатые справочники команд из официальных Programming Guide. Формат строки:
`- :КОМАНДА? <арг> — смысл — → ответ запроса`, ниже `· п:` параметры (имя, тип, диапазон, default) и `· рем:` важные примечания.
`?` после имени = есть форма запроса. Читай только нужную секцию `## :Подсистема`.

| Файл | Серия | Команд | Примечание |
|---|---|---|---|
| [MSO5000.md](MSO5000.md) | MSO5000/DS5000 (DS5054, MSO5354...) | 520 | **MSO5204 стенда** — основной |
| [DS1000Z.md](DS1000Z.md) | DS1000Z/MSO1000Z (DS1104Z...) | 370 | бюджетная серия |
| [DHO800900.md](DHO800900.md) | DHO814/DHO804/DHO914/DHO924 | 560 | новое поколение 12 бит |
| [DS7000.md](DS7000.md) | DS7000/MSO7000 (DS70504...) | 490 | |
| [MSO8000.md](MSO8000.md) | MSO8000 (MSO80404...) | 588 | топ-серия |

## Общее для всех пяти (SCPI совместимость ~90%)

- `*IDN?` → `RIGOL TECHNOLOGIES,<model>,<serial>,<sw version>`
- `*RST` `*CLS` `*OPC` `*OPC?` `*WAI` `*ESR?` `*STB?` `*SRE` `*ESE` — стандартные
- `:SYSTem:ERRor[:NEXT]?` → `-113,"Undefined header;..."` (0,"No error..." в конце очереди)
- `:RUN` / `:STOP` / `:SINGle` / `:AUToscale` / `:FORce` — запуск/стоп/авто
- Дерево подсистем: ACQuire, CHANnel<n>, TIMebase, TRIGger, MEASure, CURSor, MATH, WAVeform, DISPlay, SYSTem, SEED... (полн. список в дайджесте)

## Чтение осциллограмм (критично для драйвера)

1. `:WAVeform:SOURce CHANnel1` — источник (CHANnel1..4, MATH1..4, D0..15 на MSO)
2. `:WAVeform:MODE {NORMal|MAXimum|RAW}` — NORM=с экрана (~1200 точек), RAW=из памяти (глубина)
3. `:WAVeform:FORMat {BYTE|WORD|ASCii}` — BYTE=1 байт/точку, WORD=2 байта, ASC=напряжения через ","
4. `:WAVeform:STARt <n>` / `:WAVeform:STOP <n>` — если точек > лимита за раз, читать батчами (для RAW)
5. `:WAVeform:DATA?` → TMC-заголовок `#9NNNNNNNNN` + бинарные данные (или ASCII при ASC)
   - Лимит за один запрос: BYTE 250000 / WORD 125000 / ASC 15625 точек (DS1000Z; см. рем в дайджесте)
   - Цифровые каналы D0-D15 всегда возвращаются BYTE
6. `:WAVeform:PREamble?` → 10 значений через ",":
   `<format>,<type>,<points>,<count>,<xincrement>,<xorigin>,<xreference>,<yincrement>,<yorigin>,<yreference>`
   - format: 0=BYTE, 1=WORD, 2=ASC; type: 0=NORMal, 1=MAXimum, 2=RAW
7. Преобразование: `V[i] = (raw[i] − YORigin − YREFerence) × YINCrement`;
   `t[i] = XORigin + (i − XREFerence) × XINCrement` (XREFerence всегда 0)
8. WORD: 2 байта/точку, значение 0x0000–0x3FFF (14-бит код ЦАП); BYTE: 1 байт 0x00–0xFF

## Отличия семейств

- **MSO5000**: 4 аналоговых + 16 цифровых каналов; MEASure до 10 ITEM одновр., 41 вид измерений `:MEASure:ITEM <item>,<src>`; есть DVM; `:WAVeform:POINts` до 200M pts (опция).
- **DS1000Z**: каналы CHANnel1..4 + MATH + D0..D15 (MSO); `:WAVeform:DATA` RAW батчи; LA/декодеры I2C/SPI/UART/CAN.
- **DHO800/900**: 12-бит АЦП; `:WAVeform:POINts` до 50M; HISTogram подсистема; сохранение `:SAVea/Load`.
- **DS7000/MSO7000**: до 50M pts; похож на MSO5000 по структуре.
- **MSO8000**: до 50M pts; доп. JOG/zone trigger; анализ (mask/histogram) шире.

## VISA-адресация

- USB: `USB0::0x1AB1::0x0515::MS5A263702601::INSTR` (VID 0x1AB1 Rigol; 0x0515 = MSO5000)
- LAN (LXI): `TCPIP0::192.168.1.10::INSTR` или `TCPIP0::host::hislip0::INSTR` (HiSLIP порт 4880, MSO5000/8000), legacy `::5555::SOCKET`
- Стенд: MSO5204 = `USB0::0x1AB1::0x0515::MS5A263702601::INSTR` (см. all_ports.yaml)

## Как писать драйвер в lib_visa

1. Наследник базового класса категории `oscilloscope` (создать по образцу `power_supply/base_power_supply.py`)
2. SCPI-строки — в датакласс `CommList`/`DeviceSpecs` с плейсхолдерами `{channel}` и т.п.
3. Один VISA-ресурс на имя в `all_ports.yaml`; factory.py регистрирует класс по ключу
