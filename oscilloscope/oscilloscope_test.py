from .base_oscilloscope import CommList, DeviceSpecs, BaseOscilloscope
from ..base_classes.visa_comp_test import VisaCompTest, TEST_FLOAT_PORT

oscilloscope_test_commands = CommList(
    set_display=":CHANnel{channel}:DISPlay {state}",
    ask_display=":CHANnel{channel}:DISPlay?",
    set_scale=":CHANnel{channel}:SCALe {scale_V}",
    ask_scale=":CHANnel{channel}:SCALe?",
    set_offset=":CHANnel{channel}:OFFSet {offset_V}",
    ask_offset=":CHANnel{channel}:OFFSet?",
    set_coupling=":CHANnel{channel}:COUPling {coupling}",
    ask_coupling=":CHANnel{channel}:COUPling?",
    set_probe=":CHANnel{channel}:PROBe {probe}",
    ask_probe=":CHANnel{channel}:PROBe?",

    set_timebase_scale=":TIMebase:SCALe {scale_s}",
    ask_timebase_scale=":TIMebase:SCALe?",
    set_timebase_offset=":TIMebase:OFFSet {offset_s}",
    ask_timebase_offset=":TIMebase:OFFSet?",

    set_trigger_channel=":TRIGger:EDGE:SOURce CHANnel{channel}",
    ask_trigger_channel=":TRIGger:EDGE:SOURce?",
    set_trigger_level=":TRIGger:EDGE:LEVel {level_V}",
    ask_trigger_level=":TRIGger:EDGE:LEVel?",
    set_trigger_rise=":TRIGger:EDGE:SLOPe POS",
    set_trigger_fall=":TRIGger:EDGE:SLOPe NEG",
    set_trigger_both=":TRIGger:EDGE:SLOPe RFAL",
    ask_trigger_status=":TRIGger:STATus?",

    ask_measure=":MEASure:ITEM? {item},CHANnel{channel}",

    set_wave_source=":WAVeform:SOURce CHANnel{channel}",
    set_wave_mode=":WAVeform:MODE {mode}",
    set_wave_format=":WAVeform:FORMat {format}",
    set_wave_start=":WAVeform:STARt {start}",
    set_wave_stop=":WAVeform:STOP {stop}",
    ask_wave_data=":WAVeform:DATA?",
    ask_wave_preamble=":WAVeform:PREamble?",
)

oscilloscope_test_specs = DeviceSpecs(
    num_channels=4,
    wave_batch_points=250000
)


class OscilloscopeTest(BaseOscilloscope, VisaCompTest):
    """Виртуальный осциллограф (4 канала) для отладки без железа.

    Отвечает на любой запрос случайным float около 2.5 (порт 'test_float'),
    команды записи логируются. Полный API каналов/триггера/развёртки
    доступен как у реального прибора. Выгрузка осциллограммы
    (get_data/get_raw_data) на виртуальном приборе бросает RuntimeError:
    ответ не TMC-блок.
    """

    def __init__(self, port: str = TEST_FLOAT_PORT):
        super().__init__(port, oscilloscope_test_commands, oscilloscope_test_specs)


if __name__ == '__main__':
    import logging
    logging.basicConfig(level=logging.INFO)

    with OscilloscopeTest() as scope:
        print('IDN ->', scope.identify_yourself())
        scope.channel_1.on()
        scope.channel_1.set.scale = 0.5
        scope.channel_1.set.ac()
        scope.set.scale = 1e-3
        scope.trigger.channel = 1
        scope.trigger.level = 1.0
        scope.trigger.rise()
        scope.run()
        print('trigger status:', scope.trigger.status)
        print('CH1 Vpp:', scope.channel_1.meas.vpp)
        print('CH1 Vavg:', scope.channel_1.meas.vavg)
        print('CH2->CH1 rrdelay:', scope.channel_1.meas.rrdelay(2))
        scope.stop()
