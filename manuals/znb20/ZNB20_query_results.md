# ZNB20: прогон всех (?) запросов из списка команд

Прибор: USB0::0x0AAD::0x01A1::101920::INSTR  
Дата: 2026-11-10T11:00:59  
Подстановки: все индексы -> 1; OPEN/RESPONSE для стандартов CKIT.  
Таймаут запроса 0.4 с, 1 попытка, сброс буфера после таймаута.

| № | Команда из списка | Отправлено | Статус | Ответ / ошибка |
|---|---|---|---|---|
| 1 | `[SENSe:]CDLL:LIST:TASK?` | `SENSe:CDLL:LIST:TASK?` | НЕТ ОТВЕТА | таймаут, ошибка: -113,"Undefined header;SENSe:CDLL:LIST:TASK?" |
| 2 | `[SENSe:]CDLL:LIST?` | `SENSe:CDLL:LIST?` | НЕТ ОТВЕТА | таймаут, ошибка: -113,"Undefined header;SENSe:CDLL:LIST?" |
| 3 | `[SENSe:]CORRection:CKIT:<OnePortStandardType>:WLABel:SDATa?` | `SENSe:CORRection:CKIT:OPEN:WLABel:SDATa?` | НЕТ ОТВЕТА | таймаут, ошибка: -113,"Undefined header;SENSe:CORRection:CKIT:OPEN:WLABel:SDATa?" |
| 4 | `[SENSe:]CORRection:CKIT:<TwoPortStandard>:WLABel:SDATa?` | `SENSe:CORRection:CKIT:RESPONSE:WLABel:SDATa?` | НЕТ ОТВЕТА | таймаут, ошибка: -113,"Undefined header;SENSe:CORRection:CKIT:RESPONSE:WLABel:SDATa?" |
| 5 | `[SENSe:]CORRection:CKIT:CATalog?` | `SENSe:CORRection:CKIT:CATalog?` | OK | 'N 50 Ohm Ideal Kit,N 75 Ohm Ideal Kit,7 mm Ideal Kit,3.5 mm Ideal Kit,2.92 mm Ideal Kit,2.4 mm Ideal Kit,1.85 mm Ide... [708 байт] |
| 6 | `[SENSe:]CORRection:CKIT:LCATalog?` | `SENSe:CORRection:CKIT:LCATalog?` | OK | 'N 50 Ohm Ideal Kit,,N 75 Ohm Ideal Kit,,7 mm Ideal Kit,,3.5 mm Ideal Kit,,2.92 mm Ideal Kit,,2.4 mm Ideal Kit,,1.85 ... [764 байт] |
| 7 | `[SENSe:]CORRection:CKIT:STANdard:CATalog?` | `SENSe:CORRection:CKIT:STANdard:CATalog?` | НЕТ ОТВЕТА | таймаут, ошибка: -109,"Missing parameter;SENSe:CORRection:CKIT:STANdard:CATalog?" |
| 8 | `[SENSe:]CORRection:CKIT:STANdard:DATA?` | `SENSe:CORRection:CKIT:STANdard:DATA?` | OK |  |
| 9 | `[SENSe:]CORRection:CKIT:STANdard:LCATalog?` | `SENSe:CORRection:CKIT:STANdard:LCATalog?` | НЕТ ОТВЕТА | таймаут, ошибка: -100,"Command error;SENSe:CORRection:CKIT:STANdard:DATA?" |
| 10 | `[SENSe:]CORRection:COLLect:AUTO:PORTs:CONNection?` | `SENSe:CORRection:COLLect:AUTO:PORTs:CONNection?` | OK | 1,0,2,0 |
| 11 | `[SENSe:]CORRection:METas:CABLe:CATalog?` | `SENSe:CORRection:METas:CABLe:CATalog?` | НЕТ ОТВЕТА | таймаут, ошибка: -109,"Missing parameter;SENSe:CORRection:CKIT:STANdard:LCATalog?" |
| 12 | `[SENSe<Ch>:]CORRection:COLLect:AUTO:ASSignment:ALL:COUNt?` | `SENSe1:CORRection:COLLect:AUTO:ASSignment:ALL:COUNt?` | OK |  |
| 13 | `[SENSe<Ch>:]CORRection:COLLect:AUTO:ASSignment:COUNt?` | `SENSe1:CORRection:COLLect:AUTO:ASSignment:COUNt?` | OK |  |
| 14 | `[SENSe<Ch>:]CORRection:COLLect:CKIT:PORT<PhyPt>?` | `SENSe1:CORRection:COLLect:CKIT:PORT1?` | OK | PC35,'ZV-Z135','',MALE |
| 15 | `[SENSe<Ch>:]CORRection:CONNection:CATalog?` | `SENSe1:CORRection:CONNection:CATalog?` | OK | 'N 50 Ohm,N 75 Ohm,7 mm,3.5 mm,2.92 mm,2.4 mm,1.85 mm,7-16,Type F (75),BNC 50 Ohm,BNC 75 Ohm,SMA,4.3-10,User Conn 1,U... [129 байт] |
| 16 | `[SENSe<Ch>:]CORRection:DATA:PARameter:COUNt?` | `SENSe1:CORRection:DATA:PARameter:COUNt?` | OK | 1 |
| 17 | `[SENSe<Ch>:]CORRection:DATA:PARameter<Sfk>:PORT<PhyPt>?` | `SENSe1:CORRection:DATA:PARameter1:PORT1?` | OK | 200000,700000,501,8,LIN |
| 18 | `[SENSe<Ch>:]CORRection:DATA:PARameter<Sfk>?` | `SENSe1:CORRection:DATA:PARameter1?` | OK | 200000,700000,501,8,LIN |
| 19 | `[SENSe<Ch>:]CORRection:DATE?` | `SENSe1:CORRection:DATE?` | OK | '7/6/2026,6:55:58 AM' |
| 20 | `[SENSe<Ch>:]CORRection:OFFSet<PhyPt>:DFComp[:STATe]?` | `SENSe1:CORRection:OFFSet1:DFComp:STATe?` | OK | 0 |
| 21 | `[SENSe<Ch>:]CORRection:STIMulus:PORT<PhyPt>?` | `SENSe1:CORRection:STIMulus:PORT1?` | OK | 200000,201000,202000,203000,204000,205000,206000,207000,208000,209000,210000,211000,212000,213000,214000,215000,21600... [3507 байт] |
| 22 | `[SENSe<Ch>:]CORRection:STIMulus?` | `SENSe1:CORRection:STIMulus?` | OK | 200000,201000,202000,203000,204000,205000,206000,207000,208000,209000,210000,211000,212000,213000,214000,215000,21600... [3507 байт] |
| 23 | `[SENSe<Ch>:]HARMonic?` | `SENSe1:HARMonic?` | OK | 0 |
| 24 | `[SENSe<Ch>:]SEGMent:COUNt?` | `SENSe1:SEGMent:COUNt?` | OK | 0 |
| 25 | `[SENSe<Ch>:]SEGMent<Seg>:FREQuency:CENTer?` | `SENSe1:SEGMent1:FREQuency:CENTer?` | OK |  |
| 26 | `[SENSe<Ch>:]SEGMent<Seg>:FREQuency:SPAN?` | `SENSe1:SEGMent1:FREQuency:SPAN?` | OK |  |
| 27 | `[SENSe<Ch>:]SEGMent<Seg>:SWEep:TIME:SUM?` | `SENSe1:SEGMent1:SWEep:TIME:SUM?` | OK | 0 |
| 28 | `[SENSe<Ch>:]SWEep:GENeration:ANALog:CONDition?` | `SENSe1:SWEep:GENeration:ANALog:CONDition?` | OK | 0, "Swept mode not active." |
| 29 | `[SENSe<Chn>:]CORRection:PSTate?` | `SENSe1:CORRection:PSTate?` | OK | '' |
| 30 | `[SENSe<Chn>:]CORRection:SSTate?` | `SENSe1:CORRection:SSTate?` | OK | 'CAL OFF' |
| 31 | `CALCulate:CALValidate:RUN:RESult?` | `CALCulate:CALValidate:RUN:RESult?` | НЕТ ОТВЕТА | таймаут, ошибка: -113,"Undefined header;SENSe:CORRection:METas:CABLe:CATalog?" |
| 32 | `CALCulate:CLIMits:FAIL?` | `CALCulate:CLIMits:FAIL?` | OK | 0 |
| 33 | `CALCulate:DATA:ALL?` | `CALCulate:DATA:ALL?` | OK |  |
| 34 | `CALCulate:DATA:DALL?` | `CALCulate:DATA:DALL?` | НЕТ ОТВЕТА | таймаут, ошибка: -200,"Execution error;SENSe1:CORRection:COLLect:AUTO:ASSignment:ALL:COUNt?" |
| 35 | `CALCulate:FMODel:DEASsistant:RUN:RESult?` | `CALCulate:FMODel:DEASsistant:RUN:RESult?` | НЕТ ОТВЕТА | таймаут, ошибка: -200,"Execution error;SENSe1:CORRection:COLLect:AUTO:ASSignment:COUNt?" |
| 36 | `CALCulate:FMODel:DELT:FREQuencies:CURRent:COUNt?` | `CALCulate:FMODel:DELT:FREQuencies:CURRent:COUNt?` | НЕТ ОТВЕТА | таймаут, ошибка: -114,"Header suffix out of range;SENSe1:SEGMent1:FREQuency:CENTer?" |
| 37 | `CALCulate:FMODel:DELT:FREQuencies:CURRent?` | `CALCulate:FMODel:DELT:FREQuencies:CURRent?` | НЕТ ОТВЕТА | таймаут, ошибка: -350,"Queue overflow" |
| 38 | `CALCulate:FMODel:DELT:FREQuencies:DEFault:COUNt?` | `CALCulate:FMODel:DELT:FREQuencies:DEFault:COUNt?` | НЕТ ОТВЕТА | таймаут, ошибка: -350,"Queue overflow" |
| 39 | `CALCulate:FMODel:DELT:FREQuencies:DEFault?` | `CALCulate:FMODel:DELT:FREQuencies:DEFault?` | НЕТ ОТВЕТА | таймаут, ошибка: -113,"Undefined header;CALCulate:FMODel:DEASsistant:RUN:RESult?" |
| 40 | `CALCulate:FMODel:DELT:FREQuencies:USER:COUNt?` | `CALCulate:FMODel:DELT:FREQuencies:USER:COUNt?` | НЕТ ОТВЕТА | таймаут, ошибка: -113,"Undefined header;CALCulate:FMODel:DELT:FREQuencies:CURRent:COUNt?" |
| 41 | `CALCulate:FMODel:DELT:FREQuencies:USER?` | `CALCulate:FMODel:DELT:FREQuencies:USER?` | НЕТ ОТВЕТА | таймаут, ошибка: -113,"Undefined header;CALCulate:FMODel:DELT:FREQuencies:CURRent?" |
| 42 | `CALCulate:FMODel:DELT:SWEep:CONTrol:IFBW?` | `CALCulate:FMODel:DELT:SWEep:CONTrol:IFBW?` | НЕТ ОТВЕТА | таймаут, ошибка: -113,"Undefined header;CALCulate:FMODel:DELT:FREQuencies:DEFault:COUNt?" |
| 43 | `CALCulate:FMODel:DELT:SWEep:CONTrol:STEP?` | `CALCulate:FMODel:DELT:SWEep:CONTrol:STEP?` | НЕТ ОТВЕТА | таймаут, ошибка: -113,"Undefined header;CALCulate:FMODel:DELT:FREQuencies:DEFault?" |
| 44 | `CALCulate:LIMit:CIRCle:FAIL:ALL?` | `CALCulate:LIMit:CIRCle:FAIL:ALL?` | OK | 0,0 |
| 45 | `CALCulate:LIMit:FAIL:ALL?` | `CALCulate:LIMit:FAIL:ALL?` | OK | 0,0 |
| 46 | `CALCulate:LIMit:FAIL:DATA?` | `CALCulate:LIMit:FAIL:DATA?` | НЕТ ОТВЕТА | таймаут, ошибка: -113,"Undefined header;CALCulate:FMODel:DELT:FREQuencies:USER:COUNt?" |
| 47 | `CALCulate:LIMit:POINts:LOWer?` | `CALCulate:LIMit:POINts:LOWer?` | НЕТ ОТВЕТА | таймаут, ошибка: -113,"Undefined header;CALCulate:FMODel:DELT:FREQuencies:USER?" |
| 48 | `CALCulate:LIMit:POINts:UPPer?` | `CALCulate:LIMit:POINts:UPPer?` | НЕТ ОТВЕТА | таймаут, ошибка: -113,"Undefined header;CALCulate:FMODel:DELT:SWEep:CONTrol:IFBW?" |
| 49 | `CALCulate:PIPelining:DATA?` | `CALCulate:PIPelining:DATA?` | НЕТ ОТВЕТА | таймаут, ошибка: -113,"Undefined header;CALCulate:FMODel:DELT:SWEep:CONTrol:STEP?" |
| 50 | `CALCulate:RIPPle:FAIL:ALL?` | `CALCulate:RIPPle:FAIL:ALL?` | OK | 0,0 |
| 51 | `CALCulate<Ch>:DATA:CALL:CATalog?` | `CALCulate1:DATA:CALL:CATalog?` | OK | 'S11,S21' |
| 52 | `CALCulate<Ch>:DATA:CHANnel:ALL?` | `CALCulate1:DATA:CHANnel:ALL?` | НЕТ ОТВЕТА | таймаут, ошибка: -113,"Undefined header;CALCulate:LIMit:FAIL:DATA?" |
| 53 | `CALCulate<Ch>:DATA:CHANnel:DALL?` | `CALCulate1:DATA:CHANnel:DALL?` | НЕТ ОТВЕТА | таймаут, ошибка: -113,"Undefined header;CALCulate:LIMit:POINts:LOWer?" |
| 54 | `CALCulate<Ch>:DATA:SGRoup?` | `CALCulate1:DATA:SGRoup?` | НЕТ ОТВЕТА | таймаут, ошибка: -113,"Undefined header;CALCulate:LIMit:POINts:UPPer?" |
| 55 | `CALCulate<Ch>:PARameter:CATalog:SENDed?` | `CALCulate1:PARameter:CATalog:SENDed?` | OK | 'Trc1,S21,gen_ch1,S11' |
| 56 | `CALCulate<Ch>:PARameter:CATalog?` | `CALCulate1:PARameter:CATalog?` | OK | 'Trc1,S21,gen_ch1,S11' |
| 57 | `CALCulate<Chn>:DATA:NSWeep:COUNt?` | `CALCulate1:DATA:NSWeep:COUNt?` | OK | 0 |
| 58 | `CALCulate<Chn>:DATA:NSWeep:FIRSt?` | `CALCulate1:DATA:NSWeep:FIRSt?` | OK |  |
| 59 | `CALCulate<Chn>:DATA:NSWeep[:LAST]?` | `CALCulate1:DATA:NSWeep:LAST?` | НЕТ ОТВЕТА | таймаут, ошибка: -113,"Undefined header;CALCulate:PIPelining:DATA?" |
| 60 | `CALCulate<Chn>:DATA:STIMulus?` | `CALCulate1:DATA:STIMulus?` | OK | 1 |
| 61 | `CALCulate<Chn>:DTIMe:DATA?` | `CALCulate1:DTIMe:DATA?` | OK |  |
| 62 | `CALCulate<Chn>:DTIMe:LIMit:FAIL?` | `CALCulate1:DTIMe:LIMit:FAIL?` | OK |  |
| 63 | `CALCulate<Chn>:EYE:MASK:DATA?` | `CALCulate1:EYE:MASK:DATA?` | OK |  |
| 64 | `CALCulate<Chn>:EYE:MASK:FAIL?` | `CALCulate1:EYE:MASK:FAIL?` | OK |  |
| 65 | `CALCulate<Chn>:EYE:MEASurement:DATA?` | `CALCulate1:EYE:MEASurement:DATA?` | OK |  |
| 66 | `CALCulate<Chn>:LIMit:CIRCle:FAIL?` | `CALCulate1:LIMit:CIRCle:FAIL?` | OK | 0 |
| 67 | `CALCulate<Chn>:LIMit:FAIL?` | `CALCulate1:LIMit:FAIL?` | OK | 0 |
| 68 | `CALCulate<Chn>:LIMit:SEGMent:COUNt?` | `CALCulate1:LIMit:SEGMent:COUNt?` | OK | 0 |
| 69 | `CALCulate<Chn>:MARKer<Mk>:FUNCtion:RESult?` | `CALCulate1:MARKer1:FUNCtion:RESult?` | OK |  |
| 70 | `CALCulate<Chn>:MARKer<Mk>:REFerence:FUNCtion:RESult?` | `CALCulate1:MARKer1:REFerence:FUNCtion:RESult?` | НЕТ ОТВЕТА | таймаут, ошибка: -109,"Missing parameter;CALCulate1:DATA:CHANnel:ALL?" |
| 71 | `CALCulate<Chn>:RIPPle:FAIL?` | `CALCulate1:RIPPle:FAIL?` | OK | 0 |
| 72 | `CALCulate<Chn>:RIPPle:SEGMent:COUNt?` | `CALCulate1:RIPPle:SEGMent:COUNt?` | OK | 0 |
| 73 | `CALCulate<Chn>:RIPPle:SEGMent<Seg>:RESult?` | `CALCulate1:RIPPle:SEGMent1:RESult?` | OK |  |
| 74 | `CALCulate<Chn>:STATistics:NLINear:COMP:RESult?` | `CALCulate1:STATistics:NLINear:COMP:RESult?` | OK |  |
| 75 | `CALCulate<Chn>:STATistics:RESult?` | `CALCulate1:STATistics:RESult?` | НЕТ ОТВЕТА | таймаут, ошибка: -109,"Missing parameter;CALCulate1:DATA:CHANnel:DALL?" |
| 76 | `CALCulate<Chn>:TRANsform:DTFault:PEAK:COUNt?` | `CALCulate1:TRANsform:DTFault:PEAK:COUNt?` | НЕТ ОТВЕТА | таймаут, ошибка: -109,"Missing parameter;CALCulate1:DATA:SGRoup?" |
| 77 | `CALCulate<Chn>:TTIMe:DATA?` | `CALCulate1:TTIMe:DATA?` | OK |  |
| 78 | `CONFigure:CHANnel:CATalog?` | `CONFigure:CHANnel:CATalog?` | OK | '1,Ch1' |
| 79 | `CONFigure:CHANnel<Ch>:NAME:ID?` | `CONFigure:CHANnel1:NAME:ID?` | НЕТ ОТВЕТА | таймаут, ошибка: -350,"Queue overflow" |
| 80 | `CONFigure:CHANnel<Ch>:TRACe:CATalog?` | `CONFigure:CHANnel1:TRACe:CATalog?` | OK | '1,Trc1,2,gen_ch1' |
| 81 | `CONFigure:TRACe:CATalog?` | `CONFigure:TRACe:CATalog?` | OK | '1,Trc1,2,gen_ch1' |
| 82 | `CONFigure:TRACe:WINDow:TRACe?` | `CONFigure:TRACe:WINDow:TRACe?` | НЕТ ОТВЕТА | таймаут, ошибка: -350,"Queue overflow" |
| 83 | `CONFigure:TRACe:WINDow?` | `CONFigure:TRACe:WINDow?` | НЕТ ОТВЕТА | таймаут, ошибка: -350,"Queue overflow" |
| 84 | `CONFigure:TRACe<Trc>:CHANnel:NAME:ID?` | `CONFigure:TRACe1:CHANnel:NAME:ID?` | НЕТ ОТВЕТА | таймаут, ошибка: -113,"Undefined header;CALCulate1:TRANsform:DTFault:PEAK:COUNt?" |
| 85 | `CONFigure:TRACe<Trc>:CHANnel:NAME?` | `CONFigure:TRACe1:CHANnel:NAME?` | НЕТ ОТВЕТА | таймаут, ошибка: -350,"Queue overflow" |
| 86 | `CONFigure:TRACe<Trc>:NAME:ID?` | `CONFigure:TRACe1:NAME:ID?` | НЕТ ОТВЕТА | таймаут, ошибка: -109,"Missing parameter;CONFigure:TRACe:WINDow:TRACe?" |
| 87 | `CONTrol:GPIO:SENSe:SUMCurrent?` | `CONTrol:GPIO:SENSe:SUMCurrent?` | OK |  |
| 88 | `CONTrol:GPIO<Port>:SENSe:CURRent?` | `CONTrol:GPIO1:SENSe:CURRent?` | OK |  |
| 89 | `CONTrol:GPIO<Port>:SENSe:VOLTage?` | `CONTrol:GPIO1:SENSe:VOLTage?` | OK |  |
| 90 | `CONTrol:HANDler:INPut?` | `CONTrol:HANDler:INPut?` | OK |  |
| 91 | `CONTrol:HANDler:PASSfail:STATus?` | `CONTrol:HANDler:PASSfail:STATus?` | OK |  |
| 92 | `CONTrol:RFFE<Bus>:TEST:CLOCk:CURRent?` | `CONTrol:RFFE1:TEST:CLOCk:CURRent?` | OK |  |
| 93 | `CONTrol:RFFE<Bus>:TEST:CLOCk:VOLTage?` | `CONTrol:RFFE1:TEST:CLOCk:VOLTage?` | OK |  |
| 94 | `CONTrol:RFFE<Bus>:TEST:DATA:CURRent?` | `CONTrol:RFFE1:TEST:DATA:CURRent?` | OK |  |
| 95 | `CONTrol:RFFE<Bus>:TEST:DATA:VOLTage?` | `CONTrol:RFFE1:TEST:DATA:VOLTage?` | OK |  |
| 96 | `CONTrol:RFFE<Bus>:TEST:VIO:CURRent?` | `CONTrol:RFFE1:TEST:VIO:CURRent?` | OK |  |
| 97 | `CONTrol:RFFE<Bus>:TEST:VIO:VOLTage?` | `CONTrol:RFFE1:TEST:VIO:VOLTage?` | OK |  |
| 98 | `CONTrol<Ch>:GPIO<Port>:SHUNt?` | `CONTrol1:GPIO1:SHUNt?` | OK |  |
| 99 | `CONTrol<Ch>:RFFE<Bus>:COMMand:SEND?` | `CONTrol1:RFFE1:COMMand:SEND?` | OK |  |
| 100 | `CONTrol<Ch>:RFFE<Bus>:TEST:CLOCk:SHUNt?` | `CONTrol1:RFFE1:TEST:CLOCk:SHUNt?` | OK |  |
| 101 | `CONTrol<Ch>:RFFE<Bus>:TEST:DATA:SHUNt?` | `CONTrol1:RFFE1:TEST:DATA:SHUNt?` | OK |  |
| 102 | `CONTrol<Ch>:RFFE<Bus>:TEST:VIO:SHUNt?` | `CONTrol1:RFFE1:TEST:VIO:SHUNt?` | OK |  |
| 103 | `CONTrol<Ch>:SEGMent<SegNr>:SEQuence:COUNt?` | `CONTrol1:SEGMent1:SEQuence:COUNt?` | OK |  |
| 104 | `CONTrol<Ch>:SEQuence:COUNt?` | `CONTrol1:SEQuence:COUNt?` | OK |  |
| 105 | `DIAGnostic:HUMS:BIOS?` | `DIAGnostic:HUMS:BIOS?` | НЕТ ОТВЕТА | таймаут, ошибка: -109,"Missing parameter;CONFigure:TRACe:WINDow?" |
| 106 | `DIAGnostic:HUMS:DEVice:HISTory?` | `DIAGnostic:HUMS:DEVice:HISTory?` | НЕТ ОТВЕТА | таймаут, ошибка: -109,"Missing parameter;CONFigure:TRACe1:CHANnel:NAME:ID?" |
| 107 | `DIAGnostic:HUMS:EQUipment?` | `DIAGnostic:HUMS:EQUipment?` | НЕТ ОТВЕТА | таймаут, ошибка: -109,"Missing parameter;CONFigure:TRACe1:CHANnel:NAME?" |
| 108 | `DIAGnostic:HUMS:SECurity?` | `DIAGnostic:HUMS:SECurity?` | НЕТ ОТВЕТА | таймаут, ошибка: -109,"Missing parameter;CONFigure:TRACe1:NAME:ID?" |
| 109 | `DIAGnostic:HUMS:SERVice?` | `DIAGnostic:HUMS:SERVice?` | НЕТ ОТВЕТА | таймаут, ошибка: -350,"Queue overflow" |
| 110 | `DIAGnostic:HUMS:STORage?` | `DIAGnostic:HUMS:STORage?` | НЕТ ОТВЕТА | таймаут, ошибка: -113,"Undefined header;DIAGnostic:HUMS:DEVice:HISTory?" |
| 111 | `DIAGnostic:HUMS:SW?` | `DIAGnostic:HUMS:SW?` | НЕТ ОТВЕТА | таймаут, ошибка: -113,"Undefined header;DIAGnostic:HUMS:EQUipment?" |
| 112 | `DIAGnostic:HUMS:SYSTem:INFO?` | `DIAGnostic:HUMS:SYSTem:INFO?` | НЕТ ОТВЕТА | таймаут, ошибка: -113,"Undefined header;DIAGnostic:HUMS:SECurity?" |
| 113 | `DIAGnostic:HUMS:SYSTem:STATus:SUMMary?` | `DIAGnostic:HUMS:SYSTem:STATus:SUMMary?` | НЕТ ОТВЕТА | таймаут, ошибка: -113,"Undefined header;DIAGnostic:HUMS:SERVice?" |
| 114 | `DIAGnostic:HUMS:SYSTem:STATus?` | `DIAGnostic:HUMS:SYSTem:STATus?` | НЕТ ОТВЕТА | таймаут, ошибка: -113,"Undefined header;DIAGnostic:HUMS:STORage?" |
| 115 | `DIAGnostic:HUMS:TAGS:ALL?` | `DIAGnostic:HUMS:TAGS:ALL?` | НЕТ ОТВЕТА | таймаут, ошибка: -113,"Undefined header;DIAGnostic:HUMS:SW?" |
| 116 | `DIAGnostic:HUMS:UTILization:CUSTom:ALL?` | `DIAGnostic:HUMS:UTILization:CUSTom:ALL?` | НЕТ ОТВЕТА | таймаут, ошибка: -113,"Undefined header;DIAGnostic:HUMS:SYSTem:INFO?" |
| 117 | `DIAGnostic:HUMS:UTILization:HISTory:DETailed?` | `DIAGnostic:HUMS:UTILization:HISTory:DETailed?` | НЕТ ОТВЕТА | таймаут, ошибка: -113,"Undefined header;DIAGnostic:HUMS:SYSTem:STATus:SUMMary?" |
| 118 | `DIAGnostic:HUMS:UTILization:HISTory?` | `DIAGnostic:HUMS:UTILization:HISTory?` | НЕТ ОТВЕТА | таймаут, ошибка: -113,"Undefined header;DIAGnostic:HUMS:SYSTem:STATus?" |
| 119 | `DIAGnostic:HUMS:UTILization?` | `DIAGnostic:HUMS:UTILization?` | НЕТ ОТВЕТА | таймаут, ошибка: -113,"Undefined header;DIAGnostic:HUMS:TAGS:ALL?" |
| 120 | `DIAGnostic:HUMS[:ALL]?` | `DIAGnostic:HUMS:ALL?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 121 | `DIAGnostic:PRODuct:OPTion:INFO?` | `DIAGnostic:PRODuct:OPTion:INFO?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 122 | `DIAGnostic:SERVice:CALibration:DUE:STATe?` | `DIAGnostic:SERVice:CALibration:DUE:STATe?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 123 | `DIAGnostic:SERVice:CALibration:INTerval?` | `DIAGnostic:SERVice:CALibration:INTerval?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 124 | `DIAGnostic:SERVice:STATe?` | `DIAGnostic:SERVice:STATe?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 125 | `DISPlay:MENU:KEY:ACTion:CATalog?` | `DISPlay:MENU:KEY:ACTion:CATalog?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 126 | `DISPlay:MENU:KEY:TOOL:CATalog?` | `DISPlay:MENU:KEY:TOOL:CATalog?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 127 | `DISPlay[:WINDow<Wnd>]:CATalog?` | `DISPlay:WINDow1:CATalog?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 128 | `DISPlay[:WINDow<Wnd>]:TRACe<WndTr>:CATalog?` | `DISPlay:WINDow1:TRACe1:CATalog?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 129 | `INSTrument:PORT:COUNt?` | `INSTrument:PORT:COUNt?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 130 | `INSTrument:TPORt:COUNt?` | `INSTrument:TPORt:COUNt?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 131 | `MEMory:CATalog:COUNt?` | `MEMory:CATalog:COUNt?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 132 | `MEMory:CATalog?` | `MEMory:CATalog?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 133 | `MMEMory:CATalog:ALL?` | `MMEMory:CATalog:ALL?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 134 | `MMEMory:CATalog?` | `MMEMory:CATalog?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 135 | `MMEMory:CKIT:INFO?` | `MMEMory:CKIT:INFO?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 136 | `PROGram[:SELected]:RETVal?` | `PROGram:SELected:RETVal?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 137 | `SOURce:POWer:CORRection:TCOefficient:COUNt?` | `SOURce:POWer:CORRection:TCOefficient:COUNt?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 138 | `SOURce<Ch>:GROup:COUNt?` | `SOURce1:GROup:COUNt?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 139 | `SOURce<Ch>:POWer:CORRection:DATA:PARameter<Wv>?` | `SOURce1:POWer:CORRection:DATA:PARameter1?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 140 | `SOURce<Ch>:POWer<PhyPt>:CORRection:DATA:PARameter<Wv>:COUNt?` | `SOURce1:POWer1:CORRection:DATA:PARameter1:COUNt?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 141 | `SOURce<Ch>:POWer<PhyPt>:CORRection[:ACQuire]:VERification:RESult?` | `SOURce1:POWer1:CORRection:ACQuire:VERification:RESult?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 142 | `STATus:QUEStionable:CONDition?` | `STATus:QUEStionable:CONDition?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 143 | `STATus:QUEStionable:INTegrity:CONDition?` | `STATus:QUEStionable:INTegrity:CONDition?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 144 | `STATus:QUEStionable:INTegrity:HARDware:CONDition?` | `STATus:QUEStionable:INTegrity:HARDware:CONDition?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 145 | `STATus:QUEStionable:INTegrity:HARDware[:EVENt]?` | `STATus:QUEStionable:INTegrity:HARDware:EVENt?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 146 | `STATus:QUEStionable:INTegrity[:EVENt]?` | `STATus:QUEStionable:INTegrity:EVENt?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 147 | `STATus:QUEStionable:LIMit<Lev>:CONDition?` | `STATus:QUEStionable:LIMit1:CONDition?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 148 | `STATus:QUEStionable:LIMit<Lev>[:EVENt]?` | `STATus:QUEStionable:LIMit1:EVENt?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 149 | `STATus:QUEStionable[:EVENt]?` | `STATus:QUEStionable:EVENt?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 150 | `STATus:QUEue[:NEXT]?` | `STATus:QUEue:NEXT?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 151 | `SYSTem:COMMunicate:RDEVice:AKAL:ADDRess:ALL?` | `SYSTem:COMMunicate:RDEVice:AKAL:ADDRess:ALL?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 152 | `SYSTem:COMMunicate:RDEVice:AKAL:ADDRess:SUBModule:ALL?` | `SYSTem:COMMunicate:RDEVice:AKAL:ADDRess:SUBModule:ALL?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 153 | `SYSTem:COMMunicate:RDEVice:AKAL:CKIT:CATalog?` | `SYSTem:COMMunicate:RDEVice:AKAL:CKIT:CATalog?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 154 | `SYSTem:COMMunicate:RDEVice:AKAL:CKIT:STANdard:CATalog?` | `SYSTem:COMMunicate:RDEVice:AKAL:CKIT:STANdard:CATalog?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 155 | `SYSTem:COMMunicate:RDEVice:AKAL:DATE?` | `SYSTem:COMMunicate:RDEVice:AKAL:DATE?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 156 | `SYSTem:COMMunicate:RDEVice:AKAL:FRANge?` | `SYSTem:COMMunicate:RDEVice:AKAL:FRANge?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 157 | `SYSTem:COMMunicate:RDEVice:AKAL:PORTs?` | `SYSTem:COMMunicate:RDEVice:AKAL:PORTs?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 158 | `SYSTem:COMMunicate:RDEVice:AKAL:SDATa?` | `SYSTem:COMMunicate:RDEVice:AKAL:SDATa?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 159 | `SYSTem:COMMunicate:RDEVice:AKAL:TEMPerature?` | `SYSTem:COMMunicate:RDEVice:AKAL:TEMPerature?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 160 | `SYSTem:COMMunicate:RDEVice:AKAL:WARMup[:STATe]?` | `SYSTem:COMMunicate:RDEVice:AKAL:WARMup:STATe?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 161 | `SYSTem:COMMunicate:RDEVice:GENerator:COUNt?` | `SYSTem:COMMunicate:RDEVice:GENerator:COUNt?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 162 | `SYSTem:COMMunicate:RDEVice:GENerator<Gen>:CATalog?` | `SYSTem:COMMunicate:RDEVice:GENerator1:CATalog?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 163 | `SYSTem:COMMunicate:RDEVice:PMETer:CATalog?` | `SYSTem:COMMunicate:RDEVice:PMETer:CATalog?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 164 | `SYSTem:COMMunicate:RDEVice:PMETer:COUNt?` | `SYSTem:COMMunicate:RDEVice:PMETer:COUNt?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 165 | `SYSTem:COMMunicate:RDEVice:SMATrix:COUNt?` | `SYSTem:COMMunicate:RDEVice:SMATrix:COUNt?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 166 | `SYSTem:COMMunicate:RDEVice:SMATrix:SCAN?` | `SYSTem:COMMunicate:RDEVice:SMATrix:SCAN?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 167 | `SYSTem:COMMunicate:RDEVice:SMATrix<Matr>:CATalog?` | `SYSTem:COMMunicate:RDEVice:SMATrix1:CATalog?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 168 | `SYSTem:COMMunicate:RDEVice:SMATrix<Matr>:RELays:SWITch:COUNt?` | `SYSTem:COMMunicate:RDEVice:SMATrix1:RELays:SWITch:COUNt?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 169 | `SYSTem:COMMunicate:RDEVice:SMATrix<Matr>:SERial?` | `SYSTem:COMMunicate:RDEVice:SMATrix1:SERial?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 170 | `SYSTem:COMMunicate:SNMP:USM:USER:ALL?` | `SYSTem:COMMunicate:SNMP:USM:USER:ALL?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 171 | `SYSTem:DATA:MEMory:CATalog?` | `SYSTem:DATA:MEMory:CATalog?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 172 | `SYSTem:DATA:MEMory:OFFSet?` | `SYSTem:DATA:MEMory:OFFSet?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 173 | `SYSTem:DATA:MEMory:SIZE?` | `SYSTem:DATA:MEMory:SIZE?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 174 | `SYSTem:DFPRint?` | `SYSTem:DFPRint?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 175 | `SYSTem:ERRor:ALL?` | `SYSTem:ERRor:ALL?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 176 | `SYSTem:ERRor:COUNt?` | `SYSTem:ERRor:COUNt?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 177 | `SYSTem:ERRor[:NEXT]?` | `SYSTem:ERRor:NEXT?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 178 | `SYSTem:FREQuency?` | `SYSTem:FREQuency?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 179 | `SYSTem:HELP:HEADers?` | `SYSTem:HELP:HEADers?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 180 | `SYSTem:HELP:SYNTax:ALL?` | `SYSTem:HELP:SYNTax:ALL?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 181 | `SYSTem:HELP:SYNTax?` | `SYSTem:HELP:SYNTax?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 182 | `SYSTem:OPCHeck:PLEVel:PORT<Port>?` | `SYSTem:OPCHeck:PLEVel:PORT1?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 183 | `SYSTem:OPCHeck:SELFtest?` | `SYSTem:OPCHeck:SELFtest?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 184 | `SYSTem:VERSion?` | `SYSTem:VERSion?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 185 | `TRACe[:DATA]:STIMulus[:ALL]?` | `TRACe:DATA:STIMulus:ALL?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |
| 186 | `TRACe[:DATA][:RESPonse][:ALL]?` | `TRACe:DATA:RESPonse:ALL?` | НЕТ ОТВЕТА | таймаут, ошибка: Error: VI_ERROR_SYSTEM_ERROR (-1073807360): Unknown system error (miscellaneous error). |

**Итог: OK = 69, НЕТ ОТВЕТА = 117, пропуск = 0**


## Второй проход (только запросы с ?, без записей; пауза 0.1 с; аргументы для Missing parameter)

| № | Команда (отправлено) | Статус | Ответ / ошибка |
|---|---|---|---|
| 1 | `SENSe:CDLL:LIST:TASK?` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;SENSe:CDLL:LIST:TASK?" |
| 2 | `SENSe:CDLL:LIST?` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;SENSe:CDLL:LIST?" |
| 3 | `SENSe:CORRection:CKIT:OPEN:WLABel:SDATa?` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;SENSe:CORRection:CKIT:OPEN:WLABel:SDATa?" |
| 4 | `SENSe:CORRection:CKIT:RESPONSE:WLABel:SDATa?` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;SENSe:CORRection:CKIT:RESPONSE:WLABel:SDATa?" |
| 5 | `SENSe:CORRection:CKIT:STANdard:CATalog? OPEN` | НЕТ ОТВЕТА | ошибка: -148,"Character data not allowed;SENSe:CORRection:CKIT:STANdard:CATalog? OPEN" |
| 6 | `SENSe:CORRection:CKIT:STANdard:LCATalog?` | НЕТ ОТВЕТА | ошибка: -109,"Missing parameter;SENSe:CORRection:CKIT:STANdard:LCATalog?" |
| 7 | `SENSe:CORRection:METas:CABLe:CATalog? RIGOL` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;SENSe:CORRection:METas:CABLe:CATalog? RIGOL" |
| 8 | `CALCulate:CALValidate:RUN:RESult?` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;CALCulate:CALValidate:RUN:RESult?" |
| 9 | `CALCulate:DATA:DALL?` | НЕТ ОТВЕТА | ошибка: -109,"Missing parameter;CALCulate:DATA:DALL?" |
| 10 | `CALCulate:FMODel:DEASsistant:RUN:RESult?` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;CALCulate:FMODel:DEASsistant:RUN:RESult?" |
| 11 | `CALCulate:FMODel:DELT:FREQuencies:CURRent:COUNt?` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;CALCulate:FMODel:DELT:FREQuencies:CURRent:COUNt?" |
| 12 | `CALCulate:FMODel:DELT:FREQuencies:CURRent?` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;CALCulate:FMODel:DELT:FREQuencies:CURRent?" |
| 13 | `CALCulate:FMODel:DELT:FREQuencies:DEFault:COUNt?` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;CALCulate:FMODel:DELT:FREQuencies:DEFault:COUNt?" |
| 14 | `CALCulate:FMODel:DELT:FREQuencies:DEFault?` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;CALCulate:FMODel:DELT:FREQuencies:DEFault?" |
| 15 | `CALCulate:FMODel:DELT:FREQuencies:USER:COUNt?` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;CALCulate:FMODel:DELT:FREQuencies:USER:COUNt?" |
| 16 | `CALCulate:FMODel:DELT:FREQuencies:USER?` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;CALCulate:FMODel:DELT:FREQuencies:USER?" |
| 17 | `CALCulate:FMODel:DELT:SWEep:CONTrol:IFBW?` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;CALCulate:FMODel:DELT:SWEep:CONTrol:IFBW?" |
| 18 | `CALCulate:FMODel:DELT:SWEep:CONTrol:STEP?` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;CALCulate:FMODel:DELT:SWEep:CONTrol:STEP?" |
| 19 | `CALCulate:LIMit:FAIL:DATA?` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;CALCulate:LIMit:FAIL:DATA?" |
| 20 | `CALCulate:LIMit:POINts:LOWer?` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;CALCulate:LIMit:POINts:LOWer?" |
| 21 | `CALCulate:LIMit:POINts:UPPer?` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;CALCulate:LIMit:POINts:UPPer?" |
| 22 | `CALCulate:PIPelining:DATA?` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;CALCulate:PIPelining:DATA?" |
| 23 | `CALCulate1:DATA:CHANnel:ALL?` | НЕТ ОТВЕТА | ошибка: -109,"Missing parameter;CALCulate1:DATA:CHANnel:ALL?" |
| 24 | `CALCulate1:DATA:CHANnel:DALL?` | НЕТ ОТВЕТА | ошибка: -109,"Missing parameter;CALCulate1:DATA:CHANnel:DALL?" |
| 25 | `CALCulate1:DATA:SGRoup?` | НЕТ ОТВЕТА | ошибка: -109,"Missing parameter;CALCulate1:DATA:SGRoup?" |
| 26 | `CALCulate1:DATA:NSWeep:LAST?` | НЕТ ОТВЕТА | ошибка: -109,"Missing parameter;CALCulate1:DATA:NSWeep:LAST?" |
| 27 | `CALCulate1:MARKer1:REFerence:FUNCtion:RESult? MEAN` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;CALCulate1:MARKer1:REFerence:FUNCtion:RESult? MEAN" |
| 28 | `CALCulate1:STATistics:RESult? MEAN` | OK (2-й проход) | -45.6370453298 |
| 29 | `CALCulate1:TRANsform:DTFault:PEAK:COUNt? 1` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;CALCulate1:TRANsform:DTFault:PEAK:COUNt? 1" |
| 30 | `CONFigure:CHANnel1:NAME:ID?` | НЕТ ОТВЕТА | ошибка: -109,"Missing parameter;CONFigure:CHANnel1:NAME:ID?" |
| 31 | `CONFigure:TRACe:WINDow:TRACe?` | НЕТ ОТВЕТА | ошибка: -109,"Missing parameter;CONFigure:TRACe:WINDow:TRACe?" |
| 32 | `CONFigure:TRACe:WINDow?` | НЕТ ОТВЕТА | ошибка: -109,"Missing parameter;CONFigure:TRACe:WINDow?" |
| 33 | `CONFigure:TRACe1:CHANnel:NAME:ID?` | НЕТ ОТВЕТА | ошибка: -109,"Missing parameter;CONFigure:TRACe1:CHANnel:NAME:ID?" |
| 34 | `CONFigure:TRACe1:CHANnel:NAME?` | НЕТ ОТВЕТА | ошибка: -109,"Missing parameter;CONFigure:TRACe1:CHANnel:NAME?" |
| 35 | `CONFigure:TRACe1:NAME:ID? 'Trc1'` | OK (2-й проход) | 1 |
| 36 | `DIAGnostic:HUMS:BIOS? ALL` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;DIAGnostic:HUMS:BIOS? ALL" |
| 37 | `DIAGnostic:HUMS:DEVice:HISTory? ALL` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;DIAGnostic:HUMS:DEVice:HISTory? ALL" |
| 38 | `DIAGnostic:HUMS:EQUipment? ALL` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;DIAGnostic:HUMS:EQUipment? ALL" |
| 39 | `DIAGnostic:HUMS:SECurity? ALL` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;DIAGnostic:HUMS:SECurity? ALL" |
| 40 | `DIAGnostic:HUMS:SERVice?` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;DIAGnostic:HUMS:SERVice?" |
| 41 | `DIAGnostic:HUMS:STORage?` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;DIAGnostic:HUMS:STORage?" |
| 42 | `DIAGnostic:HUMS:SW?` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;DIAGnostic:HUMS:SW?" |
| 43 | `DIAGnostic:HUMS:SYSTem:INFO?` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;DIAGnostic:HUMS:SYSTem:INFO?" |
| 44 | `DIAGnostic:HUMS:SYSTem:STATus:SUMMary?` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;DIAGnostic:HUMS:SYSTem:STATus:SUMMary?" |
| 45 | `DIAGnostic:HUMS:SYSTem:STATus?` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;DIAGnostic:HUMS:SYSTem:STATus?" |
| 46 | `DIAGnostic:HUMS:TAGS:ALL?` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;DIAGnostic:HUMS:TAGS:ALL?" |
| 47 | `DIAGnostic:HUMS:UTILization:CUSTom:ALL?` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;DIAGnostic:HUMS:UTILization:CUSTom:ALL?" |
| 48 | `DIAGnostic:HUMS:UTILization:HISTory:DETailed?` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;DIAGnostic:HUMS:UTILization:HISTory:DETailed?" |
| 49 | `DIAGnostic:HUMS:UTILization:HISTory?` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;DIAGnostic:HUMS:UTILization:HISTory?" |
| 50 | `DIAGnostic:HUMS:UTILization?` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;DIAGnostic:HUMS:UTILization?" |
| 51 | `DIAGnostic:HUMS:ALL?` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;DIAGnostic:HUMS:ALL?" |
| 52 | `DIAGnostic:PRODuct:OPTion:INFO?` | НЕТ ОТВЕТА | ошибка: -109,"Missing parameter;DIAGnostic:PRODuct:OPTion:INFO?" |
| 53 | `DIAGnostic:SERVice:CALibration:DUE:STATe?` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;DIAGnostic:SERVice:CALibration:DUE:STATe?" |
| 54 | `DIAGnostic:SERVice:CALibration:INTerval?` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;DIAGnostic:SERVice:CALibration:INTerval?" |
| 55 | `DIAGnostic:SERVice:STATe?` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;DIAGnostic:SERVice:STATe?" |
| 56 | `DISPlay:MENU:KEY:ACTion:CATalog?` | OK (2-й проход) | ':Cal:Activation:CalManager',':Cal:Activation:PowerCal',':Cal:Calibration:RepeatCal',':Cal:Calibration:StartCalManual... [2575 байт] |
| 57 | `DISPlay:MENU:KEY:TOOL:CATalog?` | OK (2-й проход) | ':Applic:External:End',':Applic:External:Start',':Applic:ExternalTools',':Applic:EyeSettings',':Applic:Noise:End',':A... [1954 байт] |
| 58 | `DISPlay:WINDow1:CATalog?` | OK (2-й проход) | '1,1' |
| 59 | `DISPlay:WINDow1:TRACe1:CATalog?` | OK (2-й проход) | '1,Trc1' |
| 60 | `INSTrument:PORT:COUNt?` | OK (2-й проход) | 2 |
| 61 | `INSTrument:TPORt:COUNt?` | OK (2-й проход) | 2 |
| 62 | `MEMory:CATalog:COUNt?` | OK (2-й проход) | 6 |
| 63 | `MEMory:CATalog?` | OK (2-й проход) | 'visa_amp.znx,visa_passive.znx,fr.znx,TGA2367.znx,logdet.znx,Set1' |
| 64 | `MMEMory:CATalog:ALL?` | OK (2-й проход) | Directory of C:\Users\Public\Documents\Rohde-Schwarz\VNA\, 120914, 472353177600, 05-03, <DIR>, , 05-03-1, <DIR>, , 05... [12861 байт] |
| 65 | `MMEMory:CATalog?` | OK (2-й проход) | 120914, 472353177600, 05-03, <DIR>, , 05-03-1, <DIR>, , 05-03-2, <DIR>, , 05-03-3, <DIR>, , calibration, <DIR>, , col... [472 байт] |
| 66 | `MMEMory:CKIT:INFO?` | OK (2-й проход) |  |
| 67 | `PROGram:SELected:RETVal?` | OK (2-й проход) | 0 |
| 68 | `SOURce:POWer:CORRection:TCOefficient:COUNt?` | OK (2-й проход) | 0 |
| 69 | `SOURce1:GROup:COUNt?` | OK (2-й проход) | 1 |
| 70 | `SOURce1:POWer:CORRection:DATA:PARameter1?` | OK (2-й проход) |  |
| 71 | `SOURce1:POWer1:CORRection:DATA:PARameter1:COUNt?` | OK (2-й проход) | 0 |
| 72 | `SOURce1:POWer1:CORRection:ACQuire:VERification:RESult?` | OK (2-й проход) | 0 |
| 73 | `STATus:QUEStionable:CONDition?` | OK (2-й проход) | 0 |
| 74 | `STATus:QUEStionable:INTegrity:CONDition?` | OK (2-й проход) | 0 |
| 75 | `STATus:QUEStionable:INTegrity:HARDware:CONDition?` | OK (2-й проход) | 0 |
| 76 | `STATus:QUEStionable:INTegrity:HARDware:EVENt?` | OK (2-й проход) | 0 |
| 77 | `STATus:QUEStionable:INTegrity:EVENt?` | OK (2-й проход) | 0 |
| 78 | `STATus:QUEStionable:LIMit1:CONDition?` | OK (2-й проход) | 0 |
| 79 | `STATus:QUEStionable:LIMit1:EVENt?` | OK (2-й проход) | 0 |
| 80 | `STATus:QUEStionable:EVENt?` | OK (2-й проход) | 0 |
| 81 | `STATus:QUEue:NEXT?` | OK (2-й проход) | -100,"Command error;MMEMory:CKIT:INFO?" |
| 82 | `SYSTem:COMMunicate:RDEVice:AKAL:ADDRess:ALL?` | OK (2-й проход) | '' |
| 83 | `SYSTem:COMMunicate:RDEVice:AKAL:ADDRess:SUBModule:ALL?` | НЕТ ОТВЕТА | ошибка: -100,"Command error;SOURce1:POWer:CORRection:DATA:PARameter1?" |
| 84 | `SYSTem:COMMunicate:RDEVice:AKAL:CKIT:CATalog?` | OK (2-й проход) | '' |
| 85 | `SYSTem:COMMunicate:RDEVice:AKAL:CKIT:STANdard:CATalog?` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;SYSTem:COMMunicate:RDEVice:AKAL:ADDRess:SUBModule:ALL?" |
| 86 | `SYSTem:COMMunicate:RDEVice:AKAL:DATE?` | НЕТ ОТВЕТА | ошибка: -109,"Missing parameter;SYSTem:COMMunicate:RDEVice:AKAL:CKIT:STANdard:CATalog?" |
| 87 | `SYSTem:COMMunicate:RDEVice:AKAL:FRANge?` | НЕТ ОТВЕТА | ошибка: -109,"Missing parameter;SYSTem:COMMunicate:RDEVice:AKAL:DATE?" |
| 88 | `SYSTem:COMMunicate:RDEVice:AKAL:PORTs?` | НЕТ ОТВЕТА | ошибка: -109,"Missing parameter;SYSTem:COMMunicate:RDEVice:AKAL:FRANge?" |
| 89 | `SYSTem:COMMunicate:RDEVice:AKAL:SDATa?` | OK (2-й проход) |  |
| 90 | `SYSTem:COMMunicate:RDEVice:AKAL:TEMPerature?` | НЕТ ОТВЕТА | ошибка: -109,"Missing parameter;SYSTem:COMMunicate:RDEVice:AKAL:PORTs?" |
| 91 | `SYSTem:COMMunicate:RDEVice:AKAL:WARMup:STATe?` | OK (2-й проход) | 0 |
| 92 | `SYSTem:COMMunicate:RDEVice:GENerator:COUNt?` | OK (2-й проход) | 0 |
| 93 | `SYSTem:COMMunicate:RDEVice:GENerator1:CATalog?` | OK (2-й проход) | '' |
| 94 | `SYSTem:COMMunicate:RDEVice:PMETer:CATalog?` | OK (2-й проход) | '' |
| 95 | `SYSTem:COMMunicate:RDEVice:PMETer:COUNt?` | OK (2-й проход) | 0 |
| 96 | `SYSTem:COMMunicate:RDEVice:SMATrix:COUNt?` | OK (2-й проход) | 0 |
| 97 | `SYSTem:COMMunicate:RDEVice:SMATrix:SCAN?` | OK (2-й проход) |  |
| 98 | `SYSTem:COMMunicate:RDEVice:SMATrix1:CATalog?` | OK (2-й проход) | '' |
| 99 | `SYSTem:COMMunicate:RDEVice:SMATrix1:RELays:SWITch:COUNt?` | OK (2-й проход) |  |
| 100 | `SYSTem:COMMunicate:RDEVice:SMATrix1:SERial?` | НЕТ ОТВЕТА | ошибка: -100,"Command error;SYSTem:COMMunicate:RDEVice:AKAL:SDATa?" |
| 101 | `SYSTem:COMMunicate:SNMP:USM:USER:ALL?` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;SYSTem:COMMunicate:RDEVice:AKAL:TEMPerature?" |
| 102 | `SYSTem:DATA:MEMory:CATalog?` | НЕТ ОТВЕТА | ошибка: -114,"Header suffix out of range;SYSTem:COMMunicate:RDEVice:SMATrix1:RELays:SWITch:COUNt?" |
| 103 | `SYSTem:DATA:MEMory:OFFSet?` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;SYSTem:COMMunicate:RDEVice:SMATrix1:SERial?" |
| 104 | `SYSTem:DATA:MEMory:SIZE?` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;SYSTem:COMMunicate:SNMP:USM:USER:ALL?" |
| 105 | `SYSTem:DFPRint?` | OK (2-й проход) | #42849<?xml version="1.0" encoding="utf-8" ?> <DeviceFootprint formatVersion="02.01" creationDate="2026-11-10T06:22:3... [2856 байт] |
| 106 | `SYSTem:ERRor:ALL?` | OK (2-й проход) | -113,"Undefined header;SYSTem:DATA:MEMory:CATalog?",-113,"Undefined header;SYSTem:DATA:MEMory:OFFSet?",-113,"Undefine... [152 байт] |
| 107 | `SYSTem:ERRor:COUNt?` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;SYSTem:ERRor:COUNt?" |
| 108 | `SYSTem:ERRor:NEXT?` | OK (2-й проход) | 0,"No error" |
| 109 | `SYSTem:FREQuency?` | НЕТ ОТВЕТА | ошибка: -109,"Missing parameter;SYSTem:FREQuency?" |
| 110 | `SYSTem:HELP:HEADers?` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;SYSTem:HELP:HEADers?" |
| 111 | `SYSTem:HELP:SYNTax:ALL?` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;SYSTem:HELP:SYNTax:ALL?" |
| 112 | `SYSTem:HELP:SYNTax?` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;SYSTem:HELP:SYNTax?" |
| 113 | `SYSTem:OPCHeck:PLEVel:PORT1?` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;SYSTem:OPCHeck:PLEVel:PORT1?" |
| 114 | `SYSTem:OPCHeck:SELFtest?` | НЕТ ОТВЕТА | ошибка: -113,"Undefined header;SYSTem:OPCHeck:SELFtest?" |
| 115 | `SYSTem:VERSion?` | OK (2-й проход) | 1999.0 |
| 116 | `TRACe:DATA:STIMulus:ALL?` | НЕТ ОТВЕТА | ошибка: -109,"Missing parameter;TRACe:DATA:STIMulus:ALL?" |
| 117 | `TRACe:DATA:RESPonse:ALL?` | НЕТ ОТВЕТА | ошибка: -109,"Missing parameter;TRACe:DATA:RESPonse:ALL?" |

**Второй проход: OK = 44, НЕТ ОТВЕТА = 73**

## Сводка

Прогон 1: 69 OK, 117 отказов. Прогон 2 (пауза 0.1 с, только запросы): +44 OK.
**Итог: 113 из 186 запросов отвечают на ZNB20 fw 2.88, 73 — нет.**

Категории оставшихся отказов:

- 50 × `-113,"Undefined header`
- 19 × `-109,"Missing parameter`
- 2 × `-100,"Command error`
- 1 × `-148,"Character data not allowed`
- 1 × `-114,"Header suffix out of range`

### Не отвечающие команды (73)

| Команда | Причина |
|---|---|
| `SENSe:CDLL:LIST:TASK?` | -113,"Undefined header |
| `SENSe:CDLL:LIST?` | -113,"Undefined header |
| `SENSe:CORRection:CKIT:OPEN:WLABel:SDATa?` | -113,"Undefined header |
| `SENSe:CORRection:CKIT:RESPONSE:WLABel:SDATa?` | -113,"Undefined header |
| `SENSe:CORRection:CKIT:STANdard:CATalog? OPEN` | -148,"Character data not allowed |
| `SENSe:CORRection:CKIT:STANdard:LCATalog?` | -109,"Missing parameter |
| `SENSe:CORRection:METas:CABLe:CATalog? RIGOL` | -113,"Undefined header |
| `CALCulate:CALValidate:RUN:RESult?` | -113,"Undefined header |
| `CALCulate:DATA:DALL?` | -109,"Missing parameter |
| `CALCulate:FMODel:DEASsistant:RUN:RESult?` | -113,"Undefined header |
| `CALCulate:FMODel:DELT:FREQuencies:CURRent:COUNt?` | -113,"Undefined header |
| `CALCulate:FMODel:DELT:FREQuencies:CURRent?` | -113,"Undefined header |
| `CALCulate:FMODel:DELT:FREQuencies:DEFault:COUNt?` | -113,"Undefined header |
| `CALCulate:FMODel:DELT:FREQuencies:DEFault?` | -113,"Undefined header |
| `CALCulate:FMODel:DELT:FREQuencies:USER:COUNt?` | -113,"Undefined header |
| `CALCulate:FMODel:DELT:FREQuencies:USER?` | -113,"Undefined header |
| `CALCulate:FMODel:DELT:SWEep:CONTrol:IFBW?` | -113,"Undefined header |
| `CALCulate:FMODel:DELT:SWEep:CONTrol:STEP?` | -113,"Undefined header |
| `CALCulate:LIMit:FAIL:DATA?` | -113,"Undefined header |
| `CALCulate:LIMit:POINts:LOWer?` | -113,"Undefined header |
| `CALCulate:LIMit:POINts:UPPer?` | -113,"Undefined header |
| `CALCulate:PIPelining:DATA?` | -113,"Undefined header |
| `CALCulate1:DATA:CHANnel:ALL?` | -109,"Missing parameter |
| `CALCulate1:DATA:CHANnel:DALL?` | -109,"Missing parameter |
| `CALCulate1:DATA:SGRoup?` | -109,"Missing parameter |
| `CALCulate1:DATA:NSWeep:LAST?` | -109,"Missing parameter |
| `CALCulate1:MARKer1:REFerence:FUNCtion:RESult? MEAN` | -113,"Undefined header |
| `CALCulate1:TRANsform:DTFault:PEAK:COUNt? 1` | -113,"Undefined header |
| `CONFigure:CHANnel1:NAME:ID?` | -109,"Missing parameter |
| `CONFigure:TRACe:WINDow:TRACe?` | -109,"Missing parameter |
| `CONFigure:TRACe:WINDow?` | -109,"Missing parameter |
| `CONFigure:TRACe1:CHANnel:NAME:ID?` | -109,"Missing parameter |
| `CONFigure:TRACe1:CHANnel:NAME?` | -109,"Missing parameter |
| `DIAGnostic:HUMS:BIOS? ALL` | -113,"Undefined header |
| `DIAGnostic:HUMS:DEVice:HISTory? ALL` | -113,"Undefined header |
| `DIAGnostic:HUMS:EQUipment? ALL` | -113,"Undefined header |
| `DIAGnostic:HUMS:SECurity? ALL` | -113,"Undefined header |
| `DIAGnostic:HUMS:SERVice?` | -113,"Undefined header |
| `DIAGnostic:HUMS:STORage?` | -113,"Undefined header |
| `DIAGnostic:HUMS:SW?` | -113,"Undefined header |
| `DIAGnostic:HUMS:SYSTem:INFO?` | -113,"Undefined header |
| `DIAGnostic:HUMS:SYSTem:STATus:SUMMary?` | -113,"Undefined header |
| `DIAGnostic:HUMS:SYSTem:STATus?` | -113,"Undefined header |
| `DIAGnostic:HUMS:TAGS:ALL?` | -113,"Undefined header |
| `DIAGnostic:HUMS:UTILization:CUSTom:ALL?` | -113,"Undefined header |
| `DIAGnostic:HUMS:UTILization:HISTory:DETailed?` | -113,"Undefined header |
| `DIAGnostic:HUMS:UTILization:HISTory?` | -113,"Undefined header |
| `DIAGnostic:HUMS:UTILization?` | -113,"Undefined header |
| `DIAGnostic:HUMS:ALL?` | -113,"Undefined header |
| `DIAGnostic:PRODuct:OPTion:INFO?` | -109,"Missing parameter |
| `DIAGnostic:SERVice:CALibration:DUE:STATe?` | -113,"Undefined header |
| `DIAGnostic:SERVice:CALibration:INTerval?` | -113,"Undefined header |
| `DIAGnostic:SERVice:STATe?` | -113,"Undefined header |
| `SYSTem:COMMunicate:RDEVice:AKAL:ADDRess:SUBModule:ALL?` | -100,"Command error |
| `SYSTem:COMMunicate:RDEVice:AKAL:CKIT:STANdard:CATalog?` | -113,"Undefined header |
| `SYSTem:COMMunicate:RDEVice:AKAL:DATE?` | -109,"Missing parameter |
| `SYSTem:COMMunicate:RDEVice:AKAL:FRANge?` | -109,"Missing parameter |
| `SYSTem:COMMunicate:RDEVice:AKAL:PORTs?` | -109,"Missing parameter |
| `SYSTem:COMMunicate:RDEVice:AKAL:TEMPerature?` | -109,"Missing parameter |
| `SYSTem:COMMunicate:RDEVice:SMATrix1:SERial?` | -100,"Command error |
| `SYSTem:COMMunicate:SNMP:USM:USER:ALL?` | -113,"Undefined header |
| `SYSTem:DATA:MEMory:CATalog?` | -114,"Header suffix out of range |
| `SYSTem:DATA:MEMory:OFFSet?` | -113,"Undefined header |
| `SYSTem:DATA:MEMory:SIZE?` | -113,"Undefined header |
| `SYSTem:ERRor:COUNt?` | -113,"Undefined header |
| `SYSTem:FREQuency?` | -109,"Missing parameter |
| `SYSTem:HELP:HEADers?` | -113,"Undefined header |
| `SYSTem:HELP:SYNTax:ALL?` | -113,"Undefined header |
| `SYSTem:HELP:SYNTax?` | -113,"Undefined header |
| `SYSTem:OPCHeck:PLEVel:PORT1?` | -113,"Undefined header |
| `SYSTem:OPCHeck:SELFtest?` | -113,"Undefined header |
| `TRACe:DATA:STIMulus:ALL?` | -109,"Missing parameter |
| `TRACe:DATA:RESPonse:ALL?` | -109,"Missing parameter |
