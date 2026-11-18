# TODO: маркеры групп команд в логе (для check_ultima/LOGS_FORMAT.md)

Дата: 2026-11-18. Спека потребителя: `check_ultima/LOGS_FORMAT.md`.
check_ultima уже **ждёт** эти маркеры и умеет работать без них — старое
поведение (построчный лог) остаётся валидным. Ничего не ломаем: это
только добавление строк в лог `hw`.

## 1. Группа «команды одного метода» — `VisaComp.group()`

Файл: `base_classes/visa_comp.py` (рядом с `_ask_parameter`/`_set_parameter`).

Контекст-менеджер:

```python
from contextlib import contextmanager

@contextmanager
def group(self, name: str):
    """Маркер в логе: эти команды — один метод. Формат: LOGS_FORMAT.md."""
    self.logger.info(f"=== BEGIN {name} ===")
    try:
        yield self
    finally:
        self.logger.info(f"=== END {name} ===")
```

Логгер тот же, что пишет `DEV: команда -> ответ` (сейчас формат строк
менять не нужно). Обёртывать только составные публичные методы, где
один вызов = много SCPI: `Meas.find_list_points`, `Meas.find_ndb_point`,
`Trace.find_3_harm`, `gen.cw`/`gen.ensure`, `safe_on` (см. п. 2).

Пример в логе:

```
=== BEGIN safe_on CH1 ===
CMD DEV=DP832A CMD=":OUTPut:CVCC? CH1" RESP="CV"
...
=== END safe_on CH1 ===
```

## 2. safe_on одним сообщением

Файлы: `power_supply/base_power_supply.py` (safe_on + wait_for_target_voltage),
`source_meter/base_source_meter.py` (safe_on).

Потребитель ждёт итог одной строкой (вместо потока опросов) — формат
строки зафиксирован в check_ultima/LOGS_FORMAT.md:

```
safe_on CH1: цель 5.0 В, опросов 12, итог CV 5.002 В, 3.2 с
```

- `CV` — ask_mode (DP832A: CV/CC/UR; TH6400/N56100: режим по току);
  для B2962A вместо CV — `compliance`/`ok` (у него нет ask_mode).
- Опросы при этом можно (позже) схлопывать в буфер group'а; пока
  достаточно дописать итоговую строку ПОСЛЕ потока опросов, не убирая их.

## 3. Приёмка

- [x] `group()` пишет `=== BEGIN/END name ===` в тот же логгер, исключение
      внутри блока не теряет `END`.
- [x] safe_on дописывает итоговую строку; опросы не пропадают.
      `wait_for_target_voltage` возвращает `(опросов, режим)`; итог — свежий
      meas.voltage после опросов. Для SMU (B2962A, без ask_mode) итог = `ok`
      (compliance падает раньше строки), в CC-режиме единицы — А.
- [x] Лог при отключённых маркерах (ошибка внутри group) остаётся
      корректным — END обязан быть (finally).
- [x] check_ultima `restore_reports.py` парсит логи с маркерами и без
      (сейчас уже так — регресс не нужен): KV_RE/SCPI_RE матчат только
      строгие CMD-строки, маркеры пропускаются.

Реализовано 2026-11-18, оффлайн-смоук `../smoke_log_markers.py` (виртуальные
приборы, без железа). НЕ опубликовано: без commit/bump/pip install.
