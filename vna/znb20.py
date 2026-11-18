import abc
from dataclasses import dataclass
from ..base_classes import VisaComp
from math import floor, ceil




@dataclass
class ZNB20Commands:
    """Контейнер для SCPI команд анализатора цепей ZNB20"""
    
    # Sweep type commands.
    # Проверено на железе (ZNB20-2Port, fw 2.88):
    #   LIN/LOG/POW — обычные развёртки по частоте/мощности;
    #   CW   — это CW TIME: ось X становится временем, прибор пишет S21(t)
    #          на фикс. частоте :FREQ:CW (на экране режим выглядит как TIME).
    #          CALC:DATA:STIM? при этом возвращает фиктивную ось 0..1,
    #          а не частоты -> Meas.find_point/find_list_points в CW не работают;
    #   POIN — режим генерации одной фиксированной точки:
    #          :SWE:TYPE POIN; :FREQ:CW <f>; :SWE:POIN 1 — непрерывное
    #          измерение на фикс. частоте, данные в CALC:DATA? FDAT постоянно
    #          обновляются. Удобно для циклов по мощности (:SOUR:POW).
    SWEEP_TYPE_LIN: str = ":SWEep:TYPE LIN;"
    SWEEP_TYPE_LOG: str = ":SWEep:TYPE LOG;"
    SWEEP_TYPE_POW: str = ":SWEep:TYPE POW;"
    SWEEP_TYPE_CW: str = ":SWEep:TYPE CW;"
    SWEEP_TYPE_POINT: str = ":SWEep:TYPE POIN;"
    
    # Power sweep commands
    POWER_START: str = ":SOURce{channel}:POWer:STARt {power_dbm};"
    POWER_STOP: str = ":SOURce{channel}:POWer:STOP {power_dbm};"
    SOURCE_FREQUENCY: str = ":SOURce{channel}:FREQuency {freq_hz};"
    SOURCE_POWER: str = ":SOURce{channel}:POWer {power};"
    
    # Frequency commands
    CW_FREQUENCY: str = ":FREQuency:CW {freq_hz};"
    FREQ_START: str = ":SENS:FREQ:STAR {freq_start};"
    FREQ_STOP: str = ":SENS:FREQ:STOP {freq_stop};"
    
    # Sweep settings
    SWEEP_POINTS: str = ":SWEep:POINts {points};"
    SWEEP_TIME: str = ":SWEep:TIME {time_sec};"
    
    # Data queries
    TRACE_DATA: str = "CALC{channel}:DATA? FDAT"
    FREQ_DATA: str = "CALCulate{channel}:DATA:STIMulus?"
    SWEEP_POINTS_QUERY: str = ":SENS{channel}:SWE:POIN?"
    
    # Trace selection
    ACTIVE_TRACE: str = "CALC:PAR:SEL '{trace_name}';"

    # Calibration queries
    CORR_STATE: str = "SENSe{channel}:CORRection:SSTate?"
    CORR_DATE: str = "SENSe{channel}:CORRection:DATE?"
    CORR_COUNT: str = "SENSe{channel}:CORRection:DATA:PARameter:COUNt?"
    CORR_PARAMS: str = "SENSe{channel}:CORRection:DATA:PARameter{num}?"
    CORR_STIMULUS: str = "SENSe{channel}:CORRection:STIMulus?"

    # Установка развёртки канала точно по сетке калибровки (без интерполяции)
    SWEEP_TYPE_LIN_CH: str = ":SENS{channel}:SWEep:TYPE LIN;"
    FREQ_STAR_CH: str = ":SENS{channel}:FREQ:STAR {freq};"
    FREQ_STOP_CH: str = ":SENS{channel}:FREQ:STOP {freq};"
    SWEEP_POINTS_CH: str = ":SENS{channel}:SWEep:POINts {points};"

    # Непрерывный CW-генератор на порту 1 (рецепт проверен на железе 2026-11-10)
    SWEEP_MODE_HOLD: str = ":SENS{channel}:SWEep:MODE HOLD;"
    INIT_CONT_OFF: str = ":INIT{channel}:CONT OFF;"
    SWEEP_TYPE_POINT_CH: str = ":SENS{channel}:SWEep:TYPE POIN;"
    CW_FREQ_CH: str = ":SENS{channel}:FREQuency:CW {freq};"
    BANDWIDTH_RES_CH: str = ":SENS{channel}:BANDwidth:RESolution {ifbw};"
    SRC_POWER_CH: str = ":SOUR{channel}:POWer {power};"
    SRC_POWER_STATE_CH: str = ":SOUR{channel}:POW{port}:STATe {state};"
    TRIGGER_SOURCE_IMM: str = ":TRIGger:SOURce IMM;"
    TRACE_DEF: str = ":CALC{channel}:PARameter:SDEF '{trace_name}','{param}';"
    TRACE_DEL: str = ":CALC{channel}:PARameter:DELete '{trace_name}';"
    TRACE_SELECT: str = ":CALC{channel}:PARameter:SELect '{trace_name}';"
    TRACE_FORMAT: str = ":CALC{channel}:FORMat {format};"
    WINDOW_ON: str = ":DISPlay:WINDow{window}:STATe ON;"
    WINDOW_SLOT_DEL: str = ":DISPlay:WINDow{window}:TRACe{index}:DELete;"
    WINDOW_FEED: str = ":DISPlay:WINDow{window}:TRACe{index}:FEED '{trace_name}';"
    WINDOW_AUTO: str = ":DISPlay:WINDow{window}:TRACe{index}:Y:AUTO ONCE;"
    CHANNEL_CATALOG: str = ":CONFigure:CHANnel:CATalog?"
    TRACE_CATALOG: str = ":CALC{channel}:PARameter:CATalog?"
    WINDOW_CATALOG: str = ":DISPlay:WINDow{window}:TRACe:CATalog?"
    CHANNEL_DELETE: str = ":INSTrument:DELete {channel};"
    MEMORY_CATALOG: str = "MEMory:CATalog?"
    MEMORY_DIR_CATALOG: str = "MMEMory:CATalog? '{path}'"
    STORE_STATE: str = "MMEMory:STORe:STATe {channel},'{path}'"
    LOAD_STATE: str = "MMEMory:LOAD:STATe {channel},'{path}'"
    SWEEP_MODE_QUERY: str = ":SENS{channel}:SWEep:MODE?"
    SWEEP_TYPE_QUERY: str = ":SENS{channel}:SWEep:TYPE?"
    SWEEP_POINTS_QUERY_CH: str = ":SENS{channel}:SWEep:POINts?"
    CW_FREQ_QUERY: str = ":SENS{channel}:FREQuency:CW?"
    SRC_POWER_QUERY: str = ":SOUR{channel}:POWer?"
    SRC_POWER_STATE_QUERY: str = ":SOUR{channel}:POW{port}:STATe?"
    BANDWIDTH_QUERY: str = ":SENS{channel}:BANDwidth:RESolution?"
    SWEEP_TYPE_POW_CH: str = ":SENS{channel}:SWEep:TYPE POW;"
    SWEEP_TIME_AUTO_CH: str = ":SENS{channel}:SWEep:TIME:AUTO {state};"
    SWEEP_TIME_CH: str = ":SENS{channel}:SWEep:TIME {time};"
    AVER_COUNT_CH: str = ":SENS{channel}:AVERage:COUNt {count};"
    AVER_STATE_CH: str = ":SENS{channel}:AVERage:STATe {state};"
    INIT_CONT_ON: str = ":INIT{channel}:CONT ON;"
    POW_START_CH: str = ":SOUR{channel}:POWer:STARt {power};"
    POW_STOP_CH: str = ":SOUR{channel}:POWer:STOP {power};"
    Y_RLEVEL: str = ":DISPlay:WINDow{window}:TRACe{index}:Y:RLEVel {value};"
    Y_PDIV: str = ":DISPlay:WINDow{window}:TRACe{index}:Y:PDIVision {value};"
    Y_RPOS: str = ":DISPlay:WINDow{window}:TRACe{index}:Y:RPOSition {value};"


class SweepType:
    """Управление типом развертки"""
    
    def __init__(self, device: VisaComp, comlist: ZNB20Commands):
        self._device = device
        self._comlist = comlist

    def lin(self):
        """Установить линейный тип развертки (LIN)"""
        self._device._set_parameter(self._comlist.SWEEP_TYPE_LIN)
        return self._device

    def log(self):
        """Установить логарифмический тип развертки (LOG)"""
        self._device._set_parameter(self._comlist.SWEEP_TYPE_LOG)
        return self._device

    def pow(self):
        """Установить развертку по мощности (POW)"""
        self._device._set_parameter(self._comlist.SWEEP_TYPE_POW)
        return self._device

    def cw(self):
        """Установить CW-развёртку. На ZNB это CW TIME: ось X = время.

        Прибор пишет S21(t) на фикс. частоте freq.set_cw().
        Внимание: meas.freq_data() возвращает фиктивную ось 0..1 (не частоты),
        find_point/find_list_points в этом режиме не работают.
        """
        self._device._set_parameter(self._comlist.SWEEP_TYPE_CW)
        return self._device

    def point(self):
        """Режим генерации одной фиксированной точки (POIN).

        В GUI прибора (fw 2.88) этот режим подписан как "CW".
        Проверено на железе: SWE:TYPE POIN + freq.set_cw() + sweep.set_points(1)
        даёт непрерывное измерение на фикс. частоте: meas.amp_data() постоянно
        обновляется, после power.set_source_power() нужен паз ~0.25-0.5 с.
        Рабочий сценарий - циклы по мощности источника с чтением amp_data.
        """
        self._device._set_parameter(self._comlist.SWEEP_TYPE_POINT)
        return self._device


class Frequency:
    """Управление частотой"""
    
    def __init__(self, device: VisaComp, comlist: ZNB20Commands):
        self._device = device
        self._comlist = comlist

    def set_range(self, freq_start: float, freq_stop: float):
        """Установить диапазон частот"""
        self._device._set_parameter(self._comlist.FREQ_START.format(freq_start=freq_start))
        self._device._set_parameter(self._comlist.FREQ_STOP.format(freq_stop=freq_stop))

    def set_cw(self, freq_hz: float):
        """Установить CW частоту в Гц"""
        self._device._set_parameter(self._comlist.CW_FREQUENCY.format(freq_hz=freq_hz))
    
    def set_source_frequency(self, channel: int, freq_hz: float):
        """Установить POW частоту в Гц"""
        self._device._set_parameter(self._comlist.SOURCE_FREQUENCY.format(channel=channel, freq_hz=freq_hz))


class Power:
    """Управление мощностью"""
    
    def __init__(self, device: VisaComp, comlist: ZNB20Commands):
        self._device = device
        self._comlist = comlist

    def set_start(self,channel:int, power_dbm: float):
        """Установить начальную мощность в dBm"""
        self._device._set_parameter(self._comlist.POWER_START.format(channel=channel, power_dbm=power_dbm))
    
    def set_stop(self,channel:int, power_dbm: float):
        """Установить начальную мощность в dBm"""
        self._device._set_parameter(self._comlist.POWER_STOP.format(channel=channel, power_dbm=power_dbm))
    
    def set_range(self,channel:int, power_start:float, power_stop:float):
        self.set_start(channel=channel, power_dbm= power_start)
        self.set_stop(channel=channel, power_dbm= power_stop)

    def set_source_power(self, channel: int, power: float):
        """Установить FREQ мощность в дБм"""
        self._device._set_parameter(self._comlist.SOURCE_POWER.format(channel=channel, power=power))


class Sweep:
    """Управление разверткой"""
    
    def __init__(self, device: VisaComp, comlist: ZNB20Commands):
        self._device = device
        self._comlist = comlist

    def set_points(self, points: int):
        """Установить количество точек развертки"""
        self._device._set_parameter(self._comlist.SWEEP_POINTS.format(points=points))

    def set_time(self, time_sec: float):
        """Установить время развертки в секундах"""
        self._device._set_parameter(self._comlist.SWEEP_TIME.format(time_sec=time_sec))


class Meas:
    """Управление трассами и измерениями"""
    
    def __init__(self, device: VisaComp, comlist: ZNB20Commands):
        self._device = device
        self._comlist = comlist

    def set_active_trace(self, trace_name: str):
        """Установить активную трассу"""
        self._device._set_parameter(self._comlist.ACTIVE_TRACE.format(trace_name=trace_name))

    def amp_data(self, channel: int):
        """
        Возвращает данные указанной трассы
        :param channel: Номер канала (начиная с 1)
        :return: Данные трассы в формате списка чисел
        """
        response = self._device._ask_parameter(self._comlist.TRACE_DATA.format(channel=channel))
        if response.startswith("Error") or response == "Not connected":
            return []
        return [float(num) for num in response.split(',')]

    def freq_data(self, channel: int):
        """Возвращает данные частот для указанного канала"""
        response = self._device._ask_parameter(self._comlist.FREQ_DATA.format(channel=channel))
        if response.startswith("Error") or response == "Not connected":
            return []
        return [float(num) for num in response.split(',')]

    def points_quantity(self, channel: int) -> int:
        """
        Возвращает количество точек при свипировании
        :return: Количество точек (int)
        """
        response = self._device._ask_parameter(self._comlist.SWEEP_POINTS_QUERY.format(channel=channel))
        if response.startswith("Error") or response == "Not connected":
            return 0
        return int(response)
    
    def find_point(self, channel:int, point_freq_hz:float):
        freq_data = self.freq_data(channel)
        amp_data = self.amp_data(channel)
        if point_freq_hz >= max(freq_data) or point_freq_hz <min(freq_data):
            raise ValueError("Point frequency out of range")
        if self.points_quantity(channel) < 2:
            raise ValueError("Not enough points")
        step = freq_data[1] - freq_data[0]
        i_point = (point_freq_hz - freq_data[0]) / step
        point_amp_data = amp_data[floor(i_point)] + (amp_data[ceil(i_point)]  - amp_data[floor(i_point)])*(i_point - floor(i_point))
        return point_amp_data
    
    def find_list_points(self, channel: int, point_freqs_hz: list[float], freq_data: list[float]|None = None) -> list[float]:
        with self._device.group(f'find_list_points CH{channel}'):
            # Одно обращение к прибору

            amp_data = self.amp_data(channel)
            if freq_data is None:
                freq_data = self.freq_data(channel)


            if len(freq_data) < 2:
                raise ValueError("Not enough points")

            min_freq, max_freq = min(freq_data), max(freq_data)
            step = freq_data[1] - freq_data[0]

            results = []
            for point_freq_hz in point_freqs_hz:
                # Валидация для каждой точки
                if point_freq_hz >= max_freq or point_freq_hz < min_freq:
                    raise ValueError(f"Point frequency {point_freq_hz} Hz out of range [{min_freq}, {max_freq})")

                # Линейная интерполяция
                i_point = (point_freq_hz - freq_data[0]) / step
                i_floor = floor(i_point)
                i_ceil = ceil(i_point)

                # Защита от выхода за границы массива
                if i_ceil >= len(amp_data):
                    i_ceil = len(amp_data) - 1

                point_amp = amp_data[i_floor] + (amp_data[i_ceil] - amp_data[i_floor]) * (i_point - i_floor)
                results.append(point_amp)

            return results
    
    def find_ndb_point(self, x_data:list[float], y_data:list[float], n_db_value: float, x_skip:float = 0):
        """
        Находит частоту, на которой значение амплитуды равно начальному значению + n_db_value.

        :param x_data: Список частот (Гц)
        :param y_data: Список значений амплитуды (дБ)
        :param n_db_value: Искомое смещение в дБ относительно начального значения (например, -3)
        :param x_skip: Частота, до которой пропускать анализ (Гц)
        :return: Частота в Гц, где достигается искомое значение дБ
        """
        with self._device.group('find_ndb_point'):
            if len(x_data) < 2 or len(y_data) < 2:
                raise ValueError("Недостаточно точек для анализа")

            if len(x_data) != len(y_data):
                raise ValueError("Длины x_data и y_data должны совпадать")

            min_x, max_x = min(x_data), max(x_data)
            if x_skip >= max_x:
                raise ValueError("x_skip должен быть меньше максимальной частоты в данных")

            start_idx = 0
            for i, x in enumerate(x_data):
                if x >= x_skip:
                    start_idx = i
                    break

            trimmed_x = x_data[start_idx:]
            trimmed_y = y_data[start_idx:]

            start_y = trimmed_y[0]
            target_y = start_y + n_db_value

            if target_y > max(trimmed_y) or target_y < min(trimmed_y):
                return 99e9

            for i in range(len(trimmed_x) - 1):
                y1, y2 = trimmed_y[i], trimmed_y[i + 1]

                if y1 <= target_y:
                    x1, x2 = trimmed_x[i], trimmed_x[i + 1]
                    t = (target_y - y1) / (y2 - y1)
                    result_x = x1 + t * (x2 - x1)

                    return result_x

            raise ValueError(f"Значение {n_db_value} дБ не найдено в диапазоне")



class Cal:
    """Калибровка: запрос параметров и точная установка развёртки под калибровку.

    Коррекция ZNB применяется БЕЗ интерполяции только когда сетка развёртки
    канала совпадает с калибровочной (тип, диапазон, число точек).

    Основная калибровка прибора (снята с ZNB20-2Port fw 2.88, 2026-11-10,
    SSTate?='CAL', дата набора 9/11/2026 06:50): LIN, 1 МГц - 20 ГГц, 2000 точек.
    """

    # Основная калибровка = CORRection:DATA:PARameter1? прибора
    MAIN = {'star': 1_000_000, 'stop': 20_000_000_000, 'points': 2000}

    def __init__(self, device: VisaComp, comlist: ZNB20Commands):
        self._device = device
        self._comlist = comlist

    def _q(self, cmd: str):
        """Запрос без ретраев-сюрпризов: None при ошибке связи."""
        r = self._device._ask_parameter(cmd).strip()
        if r.startswith('Error') or r == 'Not connected':
            return None
        return r

    def params(self, channel: int = 1):
        """Параметры активной калибровки канала.

        Возвращает dict: state ('CAL'/'CAL OFF'), date, num (число наборов),
        star, stop, points, port, type. star/stop/points/port = None, если
        наборов нет. Формат CORRection:DATA:PARameter<N>? =
        "<start>,<stop>,<points>,<port>,<тип свипа>".
        """
        state = self._q(self._comlist.CORR_STATE.format(channel=channel))
        date = self._q(self._comlist.CORR_DATE.format(channel=channel))
        count = self._q(self._comlist.CORR_COUNT.format(channel=channel))
        num = int(float(count)) if count else 0
        out = {
            'state': state.strip("'") if state else None,
            'date': date.strip("'") if date else None,
            'num': num,
            'star': None, 'stop': None, 'points': None, 'port': None, 'type': None,
        }
        if num >= 1:
            raw = self._q(self._comlist.CORR_PARAMS.format(channel=channel, num=1))
            if raw:
                f = raw.split(',')
                if len(f) == 5:
                    out['star'] = float(f[0])
                    out['stop'] = float(f[1])
                    out['points'] = int(float(f[2]))
                    out['port'] = int(float(f[3]))
                    out['type'] = f[4].strip()
        return out

    def stimulus(self, channel: int = 1) -> list[float]:
        """Сетка калибровочных точек, Гц (пустой список, если калибровки нет)."""
        raw = self._q(self._comlist.CORR_STIMULUS.format(channel=channel))
        if not raw:
            return []
        return [float(x) for x in raw.split(',')]

    def sweep_vs_cal(self, channel: int = 1) -> dict:
        """Совпадает ли сетка развёртки канала с калибровочной.

        Возвращает {'match': bool/None, 'sweep_points': int, 'cal_points': int}.
        match=None - калибровки нет или развёртка не читается.
        """
        raw = self._q(self._comlist.FREQ_DATA.format(channel=channel))
        cal_stim = self.stimulus(channel)
        if raw is None or not cal_stim:
            return {'match': None, 'sweep_points': 0, 'cal_points': len(cal_stim)}
        sweep = [float(x) for x in raw.split(',')]
        tol = 1.0  # Гц
        match = len(sweep) == len(cal_stim) and all(
            abs(a - b) <= tol for a, b in zip(sweep, cal_stim)
        )
        return {'match': match, 'sweep_points': len(sweep), 'cal_points': len(cal_stim)}

    def main(self, channel: int = 1) -> dict:
        """Выставить развёртку канала точно по основной калибровке (без интерполяции).

        Ставит SWE:TYPE LIN + FREQ:STAR/STOP + POIN из MAIN и возвращает
        sweep_vs_cal() для контроля.
        """
        self._device._set_parameter(self._comlist.SWEEP_TYPE_LIN_CH.format(channel=channel))
        self._device._set_parameter(self._comlist.FREQ_STAR_CH.format(channel=channel, freq=self.MAIN['star']))
        self._device._set_parameter(self._comlist.FREQ_STOP_CH.format(channel=channel, freq=self.MAIN['stop']))
        self._device._set_parameter(self._comlist.SWEEP_POINTS_CH.format(channel=channel, points=self.MAIN['points']))
        return self.sweep_vs_cal(channel)


class System:
    """Системные операции прибора: очередь ошибок SCPI и файлы настроек.

    Файлы создаются/грузятся через MMEMory:STORe/LOAD:STATe в папку
    C:\\Users\\Public\\Documents\\Rohde-Schwarz\\VNA (список - MEMory:CATalog?,
    расширение .znx дописывается прибором само). Изменения, внесённые после
    загрузки файла, прибор держит временными до ручного Save на панели.
    """

    VNA_DIR = r'C:\Users\Public\Documents\Rohde-Schwarz\VNA'
    # папка пользовательских пресетов (то, что видно в диалоге recall на панели)
    SETUPS_DIR = r'C:\Users\instrument\presets'

    def __init__(self, device: VisaComp, comlist: ZNB20Commands):
        self._device = device
        self._comlist = comlist

    def drain_errors(self, limit: int = 10) -> None:
        """Вычитать очередь ошибок SCPI (чтобы ошибки не копились)."""
        for _ in range(limit):
            r = self._device._ask_parameter('SYST:ERR?').strip()
            if r.startswith('0,'):
                break

    def delete_channel(self, channel: int) -> None:
        """Удалить канал (INSTrument:DELete) и вычистить очередь ошибок."""
        self._device._set_parameter(
            self._comlist.CHANNEL_DELETE.format(channel=channel))
        self.drain_errors()

    def files(self) -> list[str]:
        """Файлы настроек в папке пресетов (MMEMory:CATalog? по SETUPS_DIR).

        ВНИМАНИЕ: MEMory:CATalog? (без пути) - это список НЕДАВНИХ файлов
        для recall, а не полный каталог: для проверки существования файла
        он не годится. Ответ MMEM:CATalog?: '<всего>,<свободно>,' затем
        тройки '<имя>,<размер>,<дата>' (<DIR> вместо размера у папок).
        """
        r = self._device._ask_parameter(
            self._comlist.MEMORY_DIR_CATALOG.format(path=self.SETUPS_DIR)).strip()
        if r.startswith('Error') or r == 'Not connected' or r == '':
            return []
        rest = [t.strip() for t in r.split(',')][2:]
        names = rest[0::3]
        sizes = rest[1::3]
        return [n.strip("'") for n, s in zip(names, sizes) if n and s != '<DIR>']

    def file_exists(self, name: str) -> bool:
        """Есть ли файл name(.znx) в списке recall."""
        return (name + '.znx') in self.files()

    def new_file(self, name: str, channel: int = 1) -> bool:
        """Создать файл name.znx с текущим состоянием канала (в SETUPS_DIR)."""
        self._device._set_parameter(
            self._comlist.STORE_STATE.format(channel=channel, path=f'{self.SETUPS_DIR}\\{name}'))
        self.drain_errors()
        return self.file_exists(name)

    def load_file(self, name: str, channel: int = 1) -> bool:
        """Загрузить файл name.znx из SETUPS_DIR в канал."""
        self._device._set_parameter(
            self._comlist.LOAD_STATE.format(channel=channel, path=f'{self.SETUPS_DIR}\\{name}'))
        self.drain_errors()  # битый/удалённый файл: -250 не оставлять в очереди
        return self.file_exists(name)


class Preset(abc.ABC):
    """Базовый класс пресетов ZNB20 (Gen, Amp, Passive).

    Подкласс обязан определить:
      - _verify_state(state): критерий "прибор сейчас в этом пресете";
      - _install(channel, window): собрать пресет заново (записи SCPI),
        вернуть слепок состояния.

    Базовые методы:
      - verify(): опросить прибор и подтвердить, что активен этот пресет;
      - apply(): если пресет уже активен - ничего не менять; иначе
        _install() и повторная проверка.
    """

    def __init__(self, device: VisaComp, comlist: ZNB20Commands, system: System):
        self._device = device
        self._comlist = comlist
        self._sys = system

    # имя файла пресета в System.SETUPS_DIR (переопределяется в подклассах)
    FILE_NAME: str | None = None

    def _read(self, cmd: str):
        r = self._device._ask_parameter(cmd).strip()
        return None if (r.startswith('Error') or r == 'Not connected' or r == '') else r.rstrip(';').strip("'")

    def _trace_names(self, cat) -> list[str]:
        """Имена трейс из ответа CATalog (формат: пары "имя,параметр" в одной кавычке)."""
        if not cat:
            return []
        fields = [f.strip().strip("'") for f in cat.strip("'").split(',')]
        return [n for n in fields[0::2] if n]

    def _channel_numbers(self, cat) -> list[int]:
        """Номера каналов из ответа CONFigure:CHANnel:CATalog? (пары "номер,имя")."""
        if not cat:
            return []
        fields = [f.strip() for f in cat.strip("'").split(',')]
        out = []
        for x in fields[0::2]:
            try:
                out.append(int(float(x)))
            except ValueError:
                continue
        return out

    def state(self, channel: int = 1, window: int = 1) -> dict:
        c = self._comlist
        return {
            'channels': self._read(c.CHANNEL_CATALOG),
            'traces': self._read(c.TRACE_CATALOG.format(channel=channel)),
            'swe_type': self._read(c.SWEEP_TYPE_QUERY.format(channel=channel)),
            'swe_mode': self._read(c.SWEEP_MODE_QUERY.format(channel=channel)),
            'window': self._read(c.WINDOW_CATALOG.format(window=window)),
        }

    @abc.abstractmethod
    def _verify_state(self, state: dict) -> bool:
        """Критерий: прибор сейчас в этом пресете?"""

    @abc.abstractmethod
    def _install(self, channel: int, window: int) -> dict:
        """Собрать пресет заново; вернуть слепок состояния."""

    def verify(self, channel: int = 1, window: int = 1) -> bool:
        """Опросить прибор и подтвердить, что активен этот пресет."""
        return self._verify_state(self.state(channel=channel, window=window))

    def apply(self, channel: int = 1, window: int = 1) -> dict:
        """Если пресет уже активен - ничего не менять; иначе установить."""
        st = self.state(channel=channel, window=window)
        if self._verify_state(st):
            return {'action': 'пресет уже активен', 'state': st}
        st = self._install(channel, window)
        return {'action': 'пресет применён', 'state': st,
                'verified': self._verify_state(st)}

    def save_file(self, channel: int = 1) -> bool:
        """Сохранить текущее состояние канала как файл этого пресета."""
        assert self.FILE_NAME, 'у пресета не задан FILE_NAME'
        return self._sys.new_file(self.FILE_NAME, channel=channel)

    def open_file(self, channel: int = 1, window: int = 1) -> dict:
        """Открыть готовый файл пресета из System.SETUPS_DIR и проверить его.

        Возвращает {'loaded': bool, 'verified': bool, 'state': dict}.
        """
        assert self.FILE_NAME, 'у пресета не задан FILE_NAME'
        loaded = self._sys.load_file(self.FILE_NAME, channel=channel)
        st = self.state(channel=channel, window=window)
        return {'loaded': loaded, 'verified': self._verify_state(st), 'state': st}


class Gen(Preset):
    """Непрерывный CW-генератор на порту 1 (рецепт проверен на железе 2026-11-10).

    Уроки железа, зашитые в рецепт:
      - SWE:MODE HOLD: остановленная развёртка = непрерывный несущий без
        перезапусков (STEPPED-генерация ZNB глушит источник между проходами
        развёртки - на осциллографе "то генерация есть, то 0");
      - только однопортовая трейса S11 и POW2 OFF: иначе ZNB циклично
        переключает источник между портами (для S21/реверса нужен порт 2);
      - IFBW 1 Гц: быстрая авторегулировка приёмника дёргает уровень источника;
      - одна трейса gen_ch1 (S11, SWR): 2-портовые трейсы держат порт 2
        задействованным (в GUI порта выглядит как "2xsingle").
    """

    TRACE_NAME = 'gen_ch1'
    FILE_NAME = 'gen_cont'
    GEN_FILE = 'gen_cont'

    def __init__(self, device: VisaComp, comlist: ZNB20Commands, system: System):
        super().__init__(device, comlist, system)

    def cw(self, channel: int = 1, freq_hz: float = 10_000_000,
           power_dbm: float = 5, ifbw_hz: float = 1, window: int = 1) -> dict:
        """Принудительно поднять генератор (без проверки режима) и вернуть слепок."""
        with self._device.group(f'gen.cw CH{channel}'):
            return self._install(channel, window, freq_hz, power_dbm, ifbw_hz)

    def _install(self, channel: int = 1, window: int = 1,
                 freq_hz: float = 10_000_000, power_dbm: float = 5,
                 ifbw_hz: float = 1) -> dict:
        """Собрать генератор заново.

        Порядок важен: HOLD до смены настроек (без циклов при настройке),
        трейса gen_ch1 до удаления посторонних (окно не должно остаться пустым).
        """
        c = self._comlist
        dev = self._device
        # генератор: остановленная развёртка держит чистое CW
        dev._set_parameter(c.SWEEP_MODE_HOLD.format(channel=channel))
        dev._set_parameter(c.INIT_CONT_OFF.format(channel=channel))
        dev._set_parameter(c.SWEEP_TYPE_POINT_CH.format(channel=channel))
        dev._set_parameter(c.SWEEP_POINTS_CH.format(channel=channel, points=1))
        dev._set_parameter(c.CW_FREQ_CH.format(channel=channel, freq=freq_hz))
        dev._set_parameter(c.SRC_POWER_CH.format(channel=channel, power=power_dbm))
        dev._set_parameter(c.BANDWIDTH_RES_CH.format(channel=channel, ifbw=ifbw_hz))
        dev._set_parameter(c.SRC_POWER_STATE_CH.format(channel=channel, port=1, state='ON'))
        dev._set_parameter(c.SRC_POWER_STATE_CH.format(channel=channel, port=2, state='OFF'))
        dev._set_parameter(c.TRIGGER_SOURCE_IMM)
        # одна трейса gen_ch1 (S11, SWR): создаём, затем удаляем ВСЕ посторонние
        # (Trc1/S21 тянет порт 2 в работу - "2xsingle"; чужие имена копятся от экспериментов)
        dev._set_parameter(c.TRACE_DEF.format(channel=channel, trace_name=self.TRACE_NAME, param='S11'))
        cat = dev._ask_parameter(c.TRACE_CATALOG.format(channel=channel))
        if cat:
            fields = [f.strip().strip("'") for f in cat.strip("'").split(',')]
            names = fields[0::2]  # CAT = пары "имя,параметр"
            for name in names:
                if name and name != self.TRACE_NAME:
                    dev._set_parameter(c.TRACE_DEL.format(channel=channel, trace_name=name))
        # окно: DELete слотов посторонних/мёртвых трейс, затем чистый FEED
        # (STAT OFF единственного окна запрещён прибором: -114)
        wcat = dev._ask_parameter(c.WINDOW_CATALOG.format(window=window))
        if wcat:
            fields = [f.strip().strip("'") for f in wcat.strip("'").split(',')]
            for slot, name in zip(fields[0::2], fields[1::2]):
                if slot.isdigit() and name != self.TRACE_NAME:
                    dev._set_parameter(c.WINDOW_SLOT_DEL.format(window=window, index=slot))
        dev._set_parameter(c.WINDOW_ON.format(window=window))
        dev._set_parameter(c.WINDOW_FEED.format(window=window, index=1, trace_name=self.TRACE_NAME))
        dev._set_parameter(c.WINDOW_AUTO.format(window=window, index=1))
        dev._set_parameter(c.TRACE_SELECT.format(channel=channel, trace_name=self.TRACE_NAME))
        dev._set_parameter(c.TRACE_FORMAT.format(channel=channel, format='SWR'))
        return self.state(channel=channel, window=window)

    def state(self, channel: int = 1, window: int = 1) -> dict:
        """Состояние генератора: каналы/трейсы/окно + все настройки порта 1."""
        c = self._comlist

        def q(cmd: str):
            r = self._device._ask_parameter(cmd).strip()
            return None if (r.startswith('Error') or r == 'Not connected' or r == '') else r.rstrip(';')

        return {
            'channels': q(c.CHANNEL_CATALOG),
            'traces': q(c.TRACE_CATALOG.format(channel=channel)),
            'window': q(c.WINDOW_CATALOG.format(window=window)),
            'swe_mode': q(c.SWEEP_MODE_QUERY.format(channel=channel)),
            'swe_type': q(c.SWEEP_TYPE_QUERY.format(channel=channel)),
            'points': q(c.SWEEP_POINTS_QUERY_CH.format(channel=channel)),
            'freq_cw': q(c.CW_FREQ_QUERY.format(channel=channel)),
            'power_dbm': q(c.SRC_POWER_QUERY.format(channel=channel)),
            'ifbw_hz': q(c.BANDWIDTH_QUERY.format(channel=channel)),
            'port1_on': q(c.SRC_POWER_STATE_QUERY.format(channel=channel, port=1)),
            'port2_on': q(c.SRC_POWER_STATE_QUERY.format(channel=channel, port=2)),
        }

    def is_generator_state(self, channel: int = 1, state: dict | None = None) -> bool:
        """Псевдоним verify() (режим генерации - это и есть пресет Gen)."""
        st = state if state is not None else self.state(channel=channel)
        return self._verify_state(st)

    def _verify_state(self, state: dict) -> bool:
        """Критерий пресета (частота/мощность/IFBW - параметры, не режим):
        POIN + 1 точка + HOLD + источник на порту 1, порт 2 выключен,
        трейса gen_ch1 на месте."""
        return (
            state.get('swe_type') == 'POIN'
            and state.get('points') == '1'
            and state.get('swe_mode') == 'HOLD'
            and state.get('port1_on') == '1'
            and state.get('port2_on') == '0'
            and self.TRACE_NAME in self._trace_names(state.get('traces'))
        )

    def ensure(self, channel: int = 1, window: int = 1,
               freq_hz: float = 10_000_000, power_dbm: float = 5,
               ifbw_hz: float = 1) -> dict:
        """Проверить режим генерации; если нет - работать через файл gen_cont.znx.

        Логика:
          - режим генерации уже стоит -> ничего не менять (правки пользователя
            остаются временными до его ручного Save);
          - иначе, если gen_cont.znx существует -> загрузить его (LOAD:STATe)
            и работать в нём;
          - файла нет (или он не генераторный) -> настроить канал по рецепту
            cw() и сохранить как gen_cont.znx.
        """
        with self._device.group(f'gen.ensure CH{channel}'):
            st = self.state(channel=channel, window=window)
            if self._verify_state(st):
                return {'action': 'уже в режиме генерации', 'state': st}

            if self._sys.file_exists(self.FILE_NAME):
                r = self.open_file(channel=channel, window=window)
                if r['verified']:
                    return {'action': f'загружен {self.FILE_NAME}.znx', 'state': r['state']}

            # файла нет / он не генераторный: настроить и создать
            st = self._install(channel, window, freq_hz, power_dbm, ifbw_hz)
            self._sys.new_file(self.FILE_NAME, channel=channel)
            return {'action': f'настроен и создан {self.FILE_NAME}.znx',
                    'state': self.state(channel=channel, window=window)}


class Amp(Preset):
    """Проверка усилителя: собирает конфигурацию пресета пользователя
    (снята с открытого пресета 2026-11-10, hmc451lc/visa_amp, слепок
    amp_preset_snapshot.json).

    Ch1 - АЧХ:   LIN 1 МГц-20 ГГц, 2000 точек, авто-время, IFBW 50 кГц,
                 +5 дБм, усреднение 10 (выкл), трейсы S21/Ref/S12/S11/S22 (MLOG).
    Ch2 - сжатие: POW-свип на CW 2 ГГц, -40.01..+5 дБм, 2000 точек,
                 ручное время 0.0868 с, 0 дБм, трейса pow (S21, MLOG).
    Все трейсы в одном окне, 5 дБ/див, RLEV 0.

    Ограничение: калибровка через SCPI не переносится - на чистом файле
    setup() ставит все настройки, но CAL будет OFF. Калибровочные данные
    живут в файле пресета (*.znx).
    """

    # Ch1 - частотный свип
    FILE_NAME = 'amp_test'
    F_STAR = 1_000_000
    F_STOP = 20_000_000_000
    POINTS = 2000
    IFBW_HZ = 50_000
    AVER_COUNT = 10
    CH1_POWER_DBM = 5
    CH1_TRACES = [('S21', 'S21'), ('Ref', 'S21'), ('S12', 'S12'),
                  ('S11', 'S11'), ('S22', 'S22')]
    # Ch2 - свип по мощности
    CW_HZ = 2_000_000_000
    P_START = -40.01
    P_STOP = 5
    CH2_POWER_DBM = 0
    CH2_SWEEP_TIME = 0.0868
    TRACE_POW = ('pow', 'S21')
    # масштаб всех трейс (RPOS в процентах: 50% = 5-е деление из 10, центр)
    SCALE_PDIV_DB = 5
    SCALE_RLEV_DB = 0
    SCALE_RPOS = 50

    def __init__(self, device: VisaComp, comlist: ZNB20Commands, system: System):
        super().__init__(device, comlist, system)

    def setup(self, channel: int = 1, window: int = 1) -> dict:
        """Проверить пресет и установить, если он не активен (см. Preset.apply)."""
        return self.apply(channel=channel, window=window)

    def state(self, channel: int = 1, window: int = 1) -> dict:
        st = super().state(channel=channel, window=window)
        st['ch1_traces'] = st['traces']
        st['ch1_swe_type'] = st['swe_type']
        # канала 2 может не быть (одноканальный файл): запрос CALC2 оставит
        # -114 в очереди - читаем только если канал существует
        if channel + 1 in self._channel_numbers(st['channels']):
            st['ch2_traces'] = self._read(self._comlist.TRACE_CATALOG.format(channel=channel + 1))
            st['ch2_swe_type'] = self._read(self._comlist.SWEEP_TYPE_QUERY.format(channel=channel + 1))
            st['ch2_cw'] = self._read(self._comlist.CW_FREQ_QUERY.format(channel=channel + 1))
        else:
            st['ch2_traces'] = None
            st['ch2_swe_type'] = None
            st['ch2_cw'] = None
        return st

    def _verify_state(self, state: dict) -> bool:
        """Пресет = оба канала с нужными свипами и ровно своими трейсами."""
        want_ch1 = {n for n, _ in self.CH1_TRACES}
        want_ch2 = {self.TRACE_POW[0]}
        return (
            state.get('swe_type') == 'LIN'
            and set(self._trace_names(state.get('traces'))) == want_ch1
            and state.get('ch2_swe_type') == 'POW'
            and set(self._trace_names(state.get('ch2_traces'))) == want_ch2
        )

    def _install(self, channel: int = 1, window: int = 1) -> dict:
        """Собрать проверку усилителя заново.

        Порядок: настройки Ch1 -> трейсы Ch1 -> трейса pow (SDEF на CALC2
        неявно создаёт канал 2) -> настройки Ch2 -> раскладка окна.
        """
        c = self._comlist
        dev = self._device

        # --- Ch1: АЧХ ---
        dev._set_parameter(c.INIT_CONT_ON.format(channel=channel))
        dev._set_parameter(c.SWEEP_TYPE_LIN_CH.format(channel=channel))
        dev._set_parameter(c.FREQ_STAR_CH.format(channel=channel, freq=self.F_STAR))
        dev._set_parameter(c.FREQ_STOP_CH.format(channel=channel, freq=self.F_STOP))
        dev._set_parameter(c.SWEEP_POINTS_CH.format(channel=channel, points=self.POINTS))
        dev._set_parameter(c.SWEEP_TIME_AUTO_CH.format(channel=channel, state='ON'))
        dev._set_parameter(c.BANDWIDTH_RES_CH.format(channel=channel, ifbw=self.IFBW_HZ))
        dev._set_parameter(c.AVER_COUNT_CH.format(channel=channel, count=self.AVER_COUNT))
        dev._set_parameter(c.AVER_STATE_CH.format(channel=channel, state='OFF'))
        dev._set_parameter(c.SRC_POWER_CH.format(channel=channel, power=self.CH1_POWER_DBM))
        dev._set_parameter(c.SRC_POWER_STATE_CH.format(channel=channel, port=1, state='ON'))
        dev._set_parameter(c.SRC_POWER_STATE_CH.format(channel=channel, port=2, state='ON'))
        dev._set_parameter(c.TRIGGER_SOURCE_IMM)

        # --- трейсы Ch1: чужие удалить, свои создать ---
        cat = dev._ask_parameter(c.TRACE_CATALOG.format(channel=channel))
        if cat:
            fields = [f.strip().strip("'") for f in cat.strip("'").split(',')]
            for name in fields[0::2]:
                if name:
                    dev._set_parameter(c.TRACE_DEL.format(channel=channel, trace_name=name))
        for name, param in self.CH1_TRACES:
            dev._set_parameter(c.TRACE_DEF.format(channel=channel, trace_name=name, param=param))
            dev._set_parameter(c.TRACE_SELECT.format(channel=channel, trace_name=name))
            dev._set_parameter(c.TRACE_FORMAT.format(channel=channel, format='MLOG'))

        # --- Ch2: свип по мощности (SDEF на CALC2 неявно создаёт канал 2) ---
        pow_name, pow_param = self.TRACE_POW
        dev._set_parameter(c.TRACE_DEF.format(channel=channel + 1, trace_name=pow_name, param=pow_param))
        dev._set_parameter(c.SWEEP_TYPE_POW_CH.format(channel=channel + 1))
        dev._set_parameter(c.CW_FREQ_CH.format(channel=channel + 1, freq=self.CW_HZ))
        dev._set_parameter(c.SWEEP_POINTS_CH.format(channel=channel + 1, points=self.POINTS))
        dev._set_parameter(c.SWEEP_TIME_CH.format(channel=channel + 1, time=self.CH2_SWEEP_TIME))
        dev._set_parameter(c.SWEEP_TIME_AUTO_CH.format(channel=channel + 1, state='OFF'))
        dev._set_parameter(c.BANDWIDTH_RES_CH.format(channel=channel + 1, ifbw=self.IFBW_HZ))
        dev._set_parameter(c.AVER_COUNT_CH.format(channel=channel + 1, count=self.AVER_COUNT))
        dev._set_parameter(c.AVER_STATE_CH.format(channel=channel + 1, state='OFF'))
        dev._set_parameter(c.SRC_POWER_CH.format(channel=channel + 1, power=self.CH2_POWER_DBM))
        dev._set_parameter(c.POW_START_CH.format(channel=channel + 1, power=self.P_START))
        dev._set_parameter(c.POW_STOP_CH.format(channel=channel + 1, power=self.P_STOP))
        dev._set_parameter(c.SRC_POWER_STATE_CH.format(channel=channel + 1, port=1, state='ON'))
        dev._set_parameter(c.SRC_POWER_STATE_CH.format(channel=channel + 1, port=2, state='ON'))
        dev._set_parameter(c.INIT_CONT_ON.format(channel=channel + 1))
        dev._set_parameter(c.TRIGGER_SOURCE_IMM)
        dev._set_parameter(c.TRACE_SELECT.format(channel=channel + 1, trace_name=pow_name))
        dev._set_parameter(c.TRACE_FORMAT.format(channel=channel + 1, format='MLOG'))

        # --- окно: вычистить слоты и разложить все шесть трейс ---
        wcat = dev._ask_parameter(c.WINDOW_CATALOG.format(window=window))
        if wcat:
            fields = [f.strip().strip("'") for f in wcat.strip("'").split(',')]
            for slot in fields[0::2]:
                if slot.isdigit():
                    dev._set_parameter(c.WINDOW_SLOT_DEL.format(window=window, index=slot))
        dev._set_parameter(c.WINDOW_ON.format(window=window))
        feed_names = [n for n, _ in self.CH1_TRACES] + [pow_name]
        for i, name in enumerate(feed_names, start=1):
            dev._set_parameter(c.WINDOW_FEED.format(window=window, index=i, trace_name=name))
            dev._set_parameter(c.Y_RLEVEL.format(window=window, index=i, value=self.SCALE_RLEV_DB))
            dev._set_parameter(c.Y_PDIV.format(window=window, index=i, value=self.SCALE_PDIV_DB))
            dev._set_parameter(c.Y_RPOS.format(window=window, index=i, value=self.SCALE_RPOS))

        return self.state(channel=channel, window=window)


class Passive(Preset):
    """Пассивные измерения: один канал, без свипирования по мощности
    (слепок с открытого пресета visa_passive, 2026-11-11).

    LIN 1 МГц-20 ГГц, 2000 точек, авто-время, IFBW 50 кГц, +5 дБм,
    усреднение 10 (выкл), POW1/POW2 ON, трейсы S21/Ref/S12/S11/S22 (MLOG).
    Окно: RLEV 0, PDIV 5, RPOS 80 (= 8-е деление из 10, см. пересчёт процентов).

    Калибровка в *.znx: setup() на чистом файле ставит настройки, CAL будет OFF.
    """

    F_STAR = 1_000_000
    F_STOP = 20_000_000_000
    POINTS = 2000
    IFBW_HZ = 50_000
    AVER_COUNT = 10
    POWER_DBM = 5
    FILE_NAME = 'passive_test'
    TRACES = [('S21', 'S21'), ('Ref', 'S21'), ('S12', 'S12'),
              ('S11', 'S11'), ('S22', 'S22')]
    SCALE_PDIV_DB = 5
    SCALE_RLEV_DB = 0
    SCALE_RPOS = 80

    def __init__(self, device: VisaComp, comlist: ZNB20Commands, system: System):
        super().__init__(device, comlist, system)

    def setup(self, channel: int = 1, window: int = 1) -> dict:
        """Проверить пресет и установить, если он не активен (см. Preset.apply)."""
        return self.apply(channel=channel, window=window)

    def _verify_state(self, state: dict) -> bool:
        """Пресет = LIN-свип и ровно пять своих трейс."""
        want = {n for n, _ in self.TRACES}
        return (
            state.get('swe_type') == 'LIN'
            and set(self._trace_names(state.get('traces'))) == want
        )

    def _install(self, channel: int = 1, window: int = 1) -> dict:
        """Собрать пассивные измерения заново."""
        c = self._comlist
        dev = self._device

        dev._set_parameter(c.INIT_CONT_ON.format(channel=channel))
        dev._set_parameter(c.SWEEP_TYPE_LIN_CH.format(channel=channel))
        dev._set_parameter(c.FREQ_STAR_CH.format(channel=channel, freq=self.F_STAR))
        dev._set_parameter(c.FREQ_STOP_CH.format(channel=channel, freq=self.F_STOP))
        dev._set_parameter(c.SWEEP_POINTS_CH.format(channel=channel, points=self.POINTS))
        dev._set_parameter(c.SWEEP_TIME_AUTO_CH.format(channel=channel, state='ON'))
        dev._set_parameter(c.BANDWIDTH_RES_CH.format(channel=channel, ifbw=self.IFBW_HZ))
        dev._set_parameter(c.AVER_COUNT_CH.format(channel=channel, count=self.AVER_COUNT))
        dev._set_parameter(c.AVER_STATE_CH.format(channel=channel, state='OFF'))
        dev._set_parameter(c.SRC_POWER_CH.format(channel=channel, power=self.POWER_DBM))
        dev._set_parameter(c.SRC_POWER_STATE_CH.format(channel=channel, port=1, state='ON'))
        dev._set_parameter(c.SRC_POWER_STATE_CH.format(channel=channel, port=2, state='ON'))
        dev._set_parameter(c.TRIGGER_SOURCE_IMM)

        cat = dev._ask_parameter(c.TRACE_CATALOG.format(channel=channel))
        if cat:
            fields = [f.strip().strip("'") for f in cat.strip("'").split(',')]
            for name in fields[0::2]:
                if name:
                    dev._set_parameter(c.TRACE_DEL.format(channel=channel, trace_name=name))
        for name, param in self.TRACES:
            dev._set_parameter(c.TRACE_DEF.format(channel=channel, trace_name=name, param=param))
            dev._set_parameter(c.TRACE_SELECT.format(channel=channel, trace_name=name))
            dev._set_parameter(c.TRACE_FORMAT.format(channel=channel, format='MLOG'))

        wcat = dev._ask_parameter(c.WINDOW_CATALOG.format(window=window))
        if wcat:
            fields = [f.strip().strip("'") for f in wcat.strip("'").split(',')]
            for slot in fields[0::2]:
                if slot.isdigit():
                    dev._set_parameter(c.WINDOW_SLOT_DEL.format(window=window, index=slot))
        dev._set_parameter(c.WINDOW_ON.format(window=window))
        for i, (name, _) in enumerate(self.TRACES, start=1):
            dev._set_parameter(c.WINDOW_FEED.format(window=window, index=i, trace_name=name))
            dev._set_parameter(c.Y_RLEVEL.format(window=window, index=i, value=self.SCALE_RLEV_DB))
            dev._set_parameter(c.Y_PDIV.format(window=window, index=i, value=self.SCALE_PDIV_DB))
            dev._set_parameter(c.Y_RPOS.format(window=window, index=i, value=self.SCALE_RPOS))

        return self.state(channel=channel, window=window)

    def state(self, channel: int = 1, window: int = 1) -> dict:
        """Слепок собранной конфигурации."""
        c = self._comlist

        def q(cmd: str):
            r = self._device._ask_parameter(cmd).strip()
            return None if (r.startswith('Error') or r == 'Not connected' or r == '') else r.rstrip(';')

        return {
            'channels': q(c.CHANNEL_CATALOG),
            'traces': q(c.TRACE_CATALOG.format(channel=channel)),
            'swe_type': q(c.SWEEP_TYPE_QUERY.format(channel=channel)),
            'window': q(c.WINDOW_CATALOG.format(window=window)),
        }


class ZNB20(VisaComp):
    """
    Анализатор цепей Rohde & Schwarz ZNB20.
    Использует композицию для организации функциональности.
    """ 
    
    def __init__(self, port: str = ''):
        super().__init__(port)
        self._comlist = ZNB20Commands()
        
        # Композиция: подклассы функциональности
        self.sweep_type = SweepType(self, self._comlist)
        self.freq = Frequency(self, self._comlist)
        self.power = Power(self, self._comlist)
        self.sweep = Sweep(self, self._comlist)
        self.meas = Meas(self, self._comlist)
        self.cal = Cal(self, self._comlist)
        self.system = System(self, self._comlist)
        self.gen = Gen(self, self._comlist, self.system)
        self.amp = Amp(self, self._comlist, self.system)
        self.passive = Passive(self, self._comlist, self.system)
        



