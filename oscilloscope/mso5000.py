"""Rigol MSO5000/DS5000 (в том числе MSO5204 стенда).

Команды по manuals/Rigol-MSO5000-Oscilloscope-ProgrammingGuide.pdf,
компактный справочник — manuals/digests/MSO5000.md.
"""

from .base_oscilloscope import CommList, DeviceSpecs, BaseOscilloscope

mso5000_commands = CommList(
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

mso5000_specs = DeviceSpecs(
    num_channels=4,
    # MSO5000 возвращает блок без документированного лимита точек,
    # батчи через STARt/STOP: RAW 1..глубина памяти (до 200M с опцией).
    wave_batch_points=250000,
)


class MSO5000(BaseOscilloscope):
    """Rigol MSO5000/DS5000 (4 канала)."""

    def __init__(self, port: str = ''):
        super().__init__(port, mso5000_commands, mso5000_specs)


# MSO5204 — модель той же серии, команды совпадают.
MSO5204 = MSO5000


if __name__ == '__main__':
    scope = MSO5204('USB0::0x1AB1::0x0515::MS5A263702601::INSTR')
    with scope:
        scope.autoscale()
        scope.trigger.channel = 1
        scope.trigger.level = 0.5
        scope.trigger.rise()
        scope.run()
        print('trigger status:', scope.trigger.status)
        print('CH1 Vpp:', scope.channel_1.meas.vpp)
        print('CH1 Vavg:', scope.channel_1.meas.vavg)
        times, volts = scope.channel_1.meas.get_data()
        print(f'CH1 screen data: {len(volts)} points, '
              f't={times[0]:.6f}..{times[-1]:.6f} s')
