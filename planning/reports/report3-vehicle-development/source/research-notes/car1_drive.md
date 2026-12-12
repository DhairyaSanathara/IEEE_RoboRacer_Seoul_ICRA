# Car1 - Google Drive folder "car_1" inventory and extracted facts

Source: Google Drive folder `car_1` (id 1LJG7hlODGhrZLve6FkdNcSBMH5b9jqx-), crawled 2026-12-12. Files were uploaded 2026-12-12 by two owners: one owner uploaded the CAD (Final+Assembly folder + .dwg/.stl/.f3z), the other the datasheets/BOM/docs.
Convention: anything marked INFERRED is my interpretation, not stated in a file.

## 0. Quick takeaways
- The folder holds: (a) a full Autodesk Inventor CAD assembly of the car ("Final Assembly.iam" + 525 parts/sub-assemblies) plus whole-assembly exports (.dwg 34 MB, .stl 119 MB, Fusion .f3z 70 MB); (b) the Bosch Future Mobility Challenge (BFMC) Powerboard v0.2 design (BOM, 1-sheet schematic excerpt, Gerbers, feature-description image, photo); (c) datasheets: Jetson Orin Nano Super Dev Kit datasheet + carrier-board spec, STM32F401 datasheet + Nucleo-F401RE images, BNO055 IMU datasheet, Hobbywing QuicRun Fusion SE motor/ESC manual + leaflet; (d) a battery product-page screenshot (Orange 7.4 V 10000 mAh 2S 35C); (e) a URM37 ultrasonic-sensor integration checklist (STM32 + FreeRTOS + micro-ROS, all boxes unchecked).
- NOT present in this folder: any datasheet for Waveshare UPS, BNO085, RealSense D455/D435i, Raspberry Pi 5 camera, DS3017/DL3017 servo, Reely Deathwaver Evo chassis, 5200 mAh or 11200 mAh LiPo. Some of these appear only as CAD part names (see section 2b).
- No measured car dimensions, weights, mount drawings or status reports are in the folder (only what CAD names and the URM37 checklist imply).

## 1. Full tree listing

Crawled 2026-12-12 via parentId queries with full pagination (pages overlapped; de-duplicated by id). Totals: car_1 has 19 direct children (1 subfolder + 18 files); subfolder Final+Assembly has 526 files (no further subfolders). Total 544 files (18 + 526) + 1 folder. Cross-checked: an ancestors query excluding octet-stream returned exactly the 18 top-level non-Inventor files + the folder.

### car_1/ (1LJG7hlODGhrZLve6FkdNcSBMH5b9jqx-)

| Path | Type | Size (bytes) | Drive id |
|---|---|---|---|
| car_1/Final+Assembly/ | application/vnd.google-apps.folder | - | 1rXKvy_iFFnLXRrsdXW71vHdszWeZdom1 |
| car_1/Final+Assembly.dwg | image/vnd.dwg | 34032073 | 1Tsued5LwoHiqI8-QV3HJdafdfG7Vhmga |
| car_1/Final+Assembly.stl | application/vnd.ms-pki.stl | 119252484 | 1wU7ZvHxECv291RPj8Gz5mC7spGiaEW6p |
| car_1/Final+Assembly.f3z | application/fusion | 69678124 | 18_3n7amc06moTuvhkDYVQfAh73Q0J31I |
| car_1/BFMC_Powerboard v0.2 BOM.xlsx | xlsx | 31097 | 1fY7o9FbfrugI6ZTHWbQXwIiobSnNrGRn |
| car_1/BFMC_Powerboard v0.2 Schematic.pdf | application/pdf | 57376 | 1ZyW1vhG4b0XNQ5zag8nyybpnQ6PgCPER |
| car_1/BFMC_Powerboard v0.2 Gerbers.zip | application/zip | 396720 | 1k5wFPQlHRjJyXrZvSA_Vx2UialFKHuUW |
| car_1/Powerboard Details.png | image/png | 459352 | 10naI-6ej_3lcO59GYF1VH5_MxDlUDQok |
| car_1/powerboard_top_view_no_phoenix(1).jpg | image/jpeg | 244031 | 14k0fWhtaKUli4SUMupxZVtqWCESw3ogU |
| car_1/Battery Details.png | image/png | 101614 | 1rJoT0i9zZ2T1RHdrzWNfJFlDlpqb1qVG |
| car_1/IMU Datasheet-2.pdf | application/pdf | 2855111 | 1KKeyLr3HBcteye3iCZ0RuhFUF-9BKGEZ |
| car_1/Jetson-Orin-Nano-DevKit-Carrier-Board-Specification_SP-11324-001_v1.3-1.pdf | application/pdf | 979573 | 1VmNOFPisdhR5gsKB7LyjNhZL9DQXVkcJ |
| car_1/jetson-orin-datasheet-nano-developer-kit-3575392-r2-1.pdf | application/pdf | 189623 | 1n8dvWuGZa6XhF1JJcdssxdERQEvuRMvt |
| car_1/stm32f401re -1.pdf | application/pdf | 2093901 | 1mnL1saKPisqT9XKRUFoYSPdUCjY41CBT |
| car_1/STM32-Nucleo-F401RE(1).png | image/png | 119687 | 1KjTTe1YtBn3y_X6cjTK9Wigd_n1KMs3w |
| car_1/STM32-Nucleo-F401RE-Pinout(1).png | image/png | 36564 | 1SiOE2DffIAbkp0lPtCtfZ4pggh2sRt_E |
| car_1/Manual_HW-SMC319DUL_QUICRUN_Fusion_SE_20220722_Motor-1.pdf | application/pdf | 1441852 | 1Yle0j3tGzyGqEekc8TS9409yDjhcTkea |
| car_1/QuicRun_Fusion_SE_Leafiet_ENs-1.pdf | application/pdf | 1017513 | 1eF4Ixm2Jc7Fwiy7gOo_bmyj6bPwgxm9- |
| car_1/URM37 Ultrasonic Sensor Integration Checklist.docx | docx | 222858 | 1GLOjIsCWaoyZkY9xE8kppRDaiPcWuRq1 |

### car_1/Final+Assembly/ (1rXKvy_iFFnLXRrsdXW71vHdszWeZdom1) - 526 Autodesk Inventor files (mimeType application/octet-stream)

Extension counts: {'iam': 173, 'ipt': 353}. Total size 160207360 bytes. Largest: Final Assembly.iam (15650816), P3766-P3768SKU4-P3767ENVELOPE v5.iam (5223936), 065-0738-000_1.ipt (5176832), Suspension Front and Rear v3.iam (4829184), 600-13768-0000-A04_ASM.iam (4572672), MV28055.ipt (4207104), MV28055_B.ipt (4186112), m3 bolt v1.ipt (2744320)

| Path | Size (bytes) | Drive id |
|---|---|---|
| Final+Assembly/032-0681-000_1.ipt | 142336 | 1b6heCr7SUrL6FmgrjT-7yn7BbK5h0kRd |
| Final+Assembly/032-0696-000_1.ipt | 142848 | 1oySKVzOuOlY8M9Kp8PtbRknxRDLtLwHt |
| Final+Assembly/032-0796-000_1.ipt | 140288 | 1jy43uJ1EHxLH_p16PrfTyPx2kOMCV-6g |
| Final+Assembly/0402_H040.ipt | 115712 | 1NnFLPY7wGUUjZnY9IPuYNNcuP_kBKLj7 |
| Final+Assembly/0402_H060.ipt | 115712 | 1EvFE4wONM2Fgxj1HONuH8AXjgaG4xNIl |
| Final+Assembly/0603_H060.ipt | 124928 | 1crrAe5YA4qRNIcxfII_xngGx9gEV7-oY |
| Final+Assembly/0603_H100.ipt | 125952 | 1CTH0yORF-yGDkbLlrocgtbsc7cnOAOly |
| Final+Assembly/064-0267-000_1.ipt | 186368 | 1o5MWDS4nPCRLrB8uaK0EoQFjOTJX7wcZ |
| Final+Assembly/064-0404-000_1.ipt | 2188800 | 1ogdoL8n2-Nk0pxcfAM8w6DnC3fxJuhHX |
| Final+Assembly/064-0437-000_1.ipt | 451584 | 1EbfXt21rEML3XLa8tZM1zRRP_yUVcNds |
| Final+Assembly/065-0738-000_1.ipt | 5176832 | 12yefUlvfhALVPvCGD_Sk9cLn_dHnTEL8 |
| Final+Assembly/074-0221-000_3.ipt | 307712 | 1bz59V1ayuvPVBdAordiLH61zcWQJWlb4 |
| Final+Assembly/074-0239-000_1.ipt | 454144 | 14IBfvTE0BohBvU2Mlz8v0R-8OPIW10ZB |
| Final+Assembly/080-1243-000_3.ipt | 1149440 | 1hbJYaIkyO_hDL4RVumCqKHjRemtSZS4M |
| Final+Assembly/080-1263-000_1_OBSOLETE.ipt | 209920 | 1Banx-xBDpKls5jvx0LDid1fDwojV-ZGO |
| Final+Assembly/080-1263-000_2.ipt | 209920 | 159Go-zw_e1WV2asJr6rA0a8Zv2hmv5n- |
| Final+Assembly/080-1483-000_2.ipt | 1153536 | 1sK_Wtnn2-bn5-t2lr3iimnjQBD4-1C2N |
| Final+Assembly/080-1655-000_3.ipt | 813568 | 1zhCY5SyZLcZNG-_JysAzi4noCh8avpQT |
| Final+Assembly/080-1656-000_3.ipt | 1353216 | 1SrLIkUrpTCemTe486YpCkr98HXKY7dp0 |
| Final+Assembly/080-1890-000_1.ipt | 2290688 | 1IYdoxnXhfxype4NOKOmpyPX5ykpoLayJ |
| Final+Assembly/080-1898-000_1.ipt | 2007040 | 1gULtpRB-RfCCK7rpsZLKhISAj8usRZ6T |
| Final+Assembly/080-2191-000_1.ipt | 1204224 | 1w3IeiRiyhHeOrl3idbOEFVfOXxD3zw5l |
| Final+Assembly/0805_H140.ipt | 148992 | 1bjypBwE6kRHpKduoD3cNZJkm6zXkaPEK |
| Final+Assembly/0805_H150.ipt | 112128 | 1KOArujmvoTOI9N8DbPp7hUJHwRWqea9I |
| Final+Assembly/0805_H160.ipt | 125440 | 1eSHogLdgr5048ZPuOze3imc-xZh0EIpL |
| Final+Assembly/085-0347-000_1.ipt | 137728 | 1eHBGJiCtBsd4zCzkEsCm2ybXsaN8qcbw |
| Final+Assembly/086-0311-000_1.ipt | 138240 | 1rkptvoOn-5n7Uf66ioEIzoqHJ9dOCC8w |
| Final+Assembly/090-0155-000_1.ipt | 135680 | 1de1-yN02aNruAYaffr0YRjtkTh-Td6fC |
| Final+Assembly/090-0172-000_1.ipt | 113152 | 1hWaIV0MjiKZH0MBAM8ATnzkHzKSlIdhN |
| Final+Assembly/090-0243-000_1.ipt | 121344 | 1djbagbTohj8MxDNRh8BsQqgP90vUr2rR |
| Final+Assembly/090-0296-000_2.ipt | 129536 | 1Y0bznl-iDI5kGTaYSo_47LaDiSFjzeS5 |
| Final+Assembly/090-0343-000_1.ipt | 117760 | 1pUjA9G-krhnD-jWaGsjU3tSfdEIjN2gl |
| Final+Assembly/090-0377-000_1.ipt | 135680 | 1x1qniZ9HxeTjV8xSTzhKR0l-JnW46jaY |
| Final+Assembly/090-0378-000_1.ipt | 118272 | 1jzVkRs-2vcB0fiXhgWoBT5X-SSwcNBC- |
| Final+Assembly/091-0022-000_1.ipt | 157184 | 1_5QQPKJ7qyGAjnvIHvxqNNeu-1argjFC |
| Final+Assembly/092-0073-000_1.ipt | 114688 | 1IEL0zHrUpbGnkcvdvWG2-YHH98QG-m2A |
| Final+Assembly/095-0180-000-TS1.ipt | 457216 | 13wNasm_Z2xrhLPeP-RaBcB3GP9kL91cr |
| Final+Assembly/095-0180-000-TS1_ASM.iam | 622592 | 1lh6O60cAWcY9NSn4FI7SiAbHRAmUjlmT |
| Final+Assembly/10372664752_ASM.iam | 74752 | 1oFu_H6rs0JNEkAUpGRllaxts8YrTB5Um |
| Final+Assembly/10890764320_ASM.iam | 114688 | 1Cz9FqwbDeXt-3-7kx2aq40rAxSt7Mvch |
| Final+Assembly/10890767520_ASM.iam | 114688 | 1VMB_kqMWIbAZRnGFlxPlpwwp6pJ5a5fJ |
| Final+Assembly/10890767920_ASM.iam | 89600 | 1tk9x6rN4CRc-R1CBPPb5Fn0Anp54iG7x |
| Final+Assembly/115-0085-000_1.ipt | 168448 | 1EmL6Go2LzD-cVyMDyffs5cbTlztSXszI |
| Final+Assembly/115-0138-000_1.ipt | 169472 | 1I23nVBQP2xlJIa1tpRVP00g7Pu_pdAc4 |
| Final+Assembly/115-0655-000_3.ipt | 190464 | 11hK8QZCsryBYvIugM9rZWsvn56SUeZTE |
| Final+Assembly/115-1921-000_3.ipt | 230400 | 1Fe9cc8jwbVGcTOg1w3qayhKNJJCFSN6D |
| Final+Assembly/115-2177-000_2.ipt | 157696 | 1zGXwMfO01cWi7y4ZxRB14pZOYi5y3KNG |
| Final+Assembly/115-2544-000_1.ipt | 173568 | 1zxA9y7v1zkvTgdoNO0j4M4fz_ZeBkp_l |
| Final+Assembly/115-2747-000_1.ipt | 168960 | 1Xcp3uNZ5uol6Bof-i0vKEgwcme1Zs9MK |
| Final+Assembly/115-2766-000_1.ipt | 174592 | 1MKpO5K8_X1OIuTdLPCrdlWi3uo532fkC |
| Final+Assembly/115-2791-000_1.ipt | 166400 | 1is1RGw5GMvPK5PGs6hFm9v7f8Qk9xq31 |
| Final+Assembly/115-2838-000_1.ipt | 181760 | 1CrANaubNqDhraLi4fgabtSRoF2gd2fBv |
| Final+Assembly/115-3110-000_1.ipt | 615424 | 1XyqOKZLPVwXHkkAnnXdFnOX9YmIRF02E |
| Final+Assembly/1206_H180.ipt | 119296 | 1gPGNBEotJAKlQ6xvYfBFyp25j1dpfYik |
| Final+Assembly/130-1221-000_1.ipt | 112640 | 19MH7xh1IsORTrfJgmyfuQOtfR-P0dZ_5 |
| Final+Assembly/130-1404-000_1.ipt | 106496 | 1aLlbD9uFhGd1Potb0-GgDwd8GU_qsq3T |
| Final+Assembly/142-13526-1000-A01-SKU0000.ipt | 98304 | 1zwteyeITVNmZKdl2fuR5wNmmM4EpHnKD |
| Final+Assembly/142-13526-1000-A01-SKU0000_ASM.iam | 143360 | 16-ynQnc3OA4mh9w74txJybaIikb2rltD |
| Final+Assembly/155-0576-000.ipt | 366592 | 1GkcMs9xmy_oeMzVFgflKjGeBpWHYW5HH |
| Final+Assembly/155-0697-000_2_AF0.ipt | 577024 | 1U8_lFubRIZUrE3rVrQtmOIrLy6yye-P5 |
| Final+Assembly/155-0697-000_2_AF1.ipt | 577024 | 10kO4WZeKip0M_UeJMzbTDc0dp-LxlXXv |
| Final+Assembly/155-0697-000_2_AF2.ipt | 577024 | 1PyXeks1JdszPuHddfV-DUxq2RSI5q5Tx |
| Final+Assembly/155-0899-000.ipt | 143872 | 1YbWnTjMbpP8gaY1ayP64wscRFJf7bpW2 |
| Final+Assembly/155-0900-000.ipt | 127488 | 1bwcO-lM2ZN-8nS1Du9PWpFhxBiHOTKnS |
| Final+Assembly/155-0901-000.ipt | 108544 | 1PHWWx9HcscwAiOMCPD9Fz7JoSOHo0Sb0 |
| Final+Assembly/155-GROGU-000.ipt | 303104 | 1MHUi4mFtQtN0ZVYogo6b_WyUwlIC9alR |
| Final+Assembly/174-0159-000_2.ipt | 153088 | 1jrdJ44f4k6A5fAV9icFV8UlKH2MAfJcp |
| Final+Assembly/18650 battery v2.iam | 154624 | 1roAp_NGUyJN8w49oyFsIHnqpw3AMX9d2 |
| Final+Assembly/18650 battery v2_1.iam | 154112 | 1McL9--XFJzbyWQp2yD-PEZ9otIrgq6wN |
| Final+Assembly/18650 battery v2_2.iam | 154624 | 185HkEXZVQ3ReESy0CIbzANjm52k411IT |
| Final+Assembly/195-3883-000_1.ipt | 127488 | 1VgkaWUS5w9jAUxolW-xu7S9gOLvre5fJ |
| Final+Assembly/1_ASM.iam | 81920 | 1VW4-4MchDjFaKJjQQel9H-EDV4HLN5qD |
| Final+Assembly/300-0518-000_1.ipt | 156672 | 1AROtxwwmFi5QJ9zduUVWPdugE9lm4yMn |
| Final+Assembly/300-0859-000_1.ipt | 157184 | 1etLK1wZKvw6fSptVswdbCXB-wRPxnECG |
| Final+Assembly/300-0868-000_3.ipt | 131072 | 1B6HzSiep5-5v8DCVlkYtoM7GLz19ZjrS |
| Final+Assembly/300-0906-000_1.ipt | 173568 | 1eGFJ6gTbF3Y9h6SKiSHLyfWtfexBdcLr |
| Final+Assembly/300-1070-000_3.ipt | 169472 | 16hSRD5ohxjgq0nzy_s-GySOBgLCh6VBX |
| Final+Assembly/300-1133-000_1.ipt | 156672 | 1LRqXW8Tm7y3GCBflGFHSXD5wCXVBl5U2 |
| Final+Assembly/300-1185-000_1.ipt | 157184 | 1gz71u2ZQztJsSeXwy0FHut5oKVAUh_6L |
| Final+Assembly/300-1253-000_1.ipt | 130048 | 1I_qpvK4HA4KPQ0cWIRCuVUVpVoCORIqD |
| Final+Assembly/300-1278-000_1.ipt | 173568 | 15cKSbfXkZRlhD1doMLXdG7t7pvEh3b7X |
| Final+Assembly/315-0992-000_1.ipt | 178688 | 1eKGUkEb6EDjzNg7Twp3s3Hl0S2YDY1UU |
| Final+Assembly/315-1022-000_1.ipt | 178688 | 13V845c4JxkUHkcBDGDY81XvS2KLvR5fq |
| Final+Assembly/316-0538-000_1.ipt | 271360 | 14dI4Wtq_13IcP1i9DtDh2vju6hUAMKm5 |
| Final+Assembly/316-0703-000_1.ipt | 189952 | 1UzLHRbtxiPbe-hfCt4vRuJUFwSK7a_Gk |
| Final+Assembly/320-1004-000_2.ipt | 310784 | 18HZ9OVbkqZo6CzDyE9JrRI3saWB0EB1d |
| Final+Assembly/330-0266-000_M2_WIFI_MODULE_ASM.iam | 79872 | 1rcuYm3sh0azMLMd-dosjl993Y2KUJ5jp |
| Final+Assembly/330-0266-000_MODULE_BOARD.ipt | 110592 | 1azn_W1LzYhKKheqxADhZ-H7AG-BRRd4a |
| Final+Assembly/3514-IMPELLER-J441-346-2_6.ipt | 1262080 | 1OB6tomJ31WNeCnmWziysbxWDOcNsipT8 |
| Final+Assembly/3514_18.ipt | 195072 | 1ez8kEzTbHtNmi0sZGEJdYTCLu7ISCiKV |
| Final+Assembly/3514_ASM_1112_ASM.iam | 407040 | 1tV3Kf32tNjLgmGFcwNqQYfRnk5vfnrzF |
| Final+Assembly/3514_ASM_2_ASM.iam | 300544 | 1mo1rfFvULdRqP9L1DKRupGwNIqWCCsAO |
| Final+Assembly/375-0137-000.ipt | 1575424 | 1HRV9juMLOO0D0Kv3KrozxG2rJQoTqMCQ |
| Final+Assembly/5960846608_ASM.iam | 75776 | 13XtDMWtqe15C0ZWhogCyx6ybeJoKXoyC |
| Final+Assembly/5960846848_ASM.iam | 73216 | 112lXaxDofUztg3fkScDaC8bUxO1qG8RJ |
| Final+Assembly/5960853488_ASM.iam | 74752 | 1v-zL2kGGOpBlwVyzLaLONLcW-_7G54Q6 |
| Final+Assembly/5960853968_ASM.iam | 73216 | 1wA8OTnAwWuFUdPmaKnHRHRY5KqPyLwGb |
| Final+Assembly/600-13768-0000-A04.ipt | 310784 | 1c7WiLO4ssNTb9HZNNW7qWOW_URGPX8ba |
| Final+Assembly/600-13768-0000-A04_ASM.iam | 4572672 | 1HL34fofjtZfN8a6mjS3ODMwksUEA5qcZ |
| Final+Assembly/6262047504_ASM.iam | 73216 | 1TmQWNy5NrVmVdHcJs8NVqOALLnTwT2wD |
| Final+Assembly/6262047984_ASM.iam | 72192 | 1bTQTvrZNlppw1Fpf_Ajdz6oU-4kbsG2d |
| Final+Assembly/6262057024_ASM.iam | 73728 | 19iT5TK0dk7bxi-IizlVIgZBkwYz6FABt |
| Final+Assembly/6262057264_ASM.iam | 71168 | 1W_Mf_kS_YnWJJ7-NAzWRm-5JpvMeVxPx |
| Final+Assembly/6262057584_ASM.iam | 70656 | 1aLY4rRkkREA7WKKl7Hwg25dwsSqkzZ1M |
| Final+Assembly/additional^NUCLEO-F401RE.ipt | 98304 | 1gkX8nm_wxrXDjBTDnzLPA1idPudqBd3M |
| Final+Assembly/ala_holkki_1.ipt | 345088 | 1hjWzuLoWLlVHD8_5HcBTOSMKOHInBll_ |
| Final+Assembly/ala_holkki_2.ipt | 345600 | 1Z3ROe6yzYZ07j02EFcCCItxnxQub1Z7_ |
| Final+Assembly/ala_holkki_3.ipt | 345088 | 15zEVPBiClSATSH0xfiHrRV8m17wDOFja |
| Final+Assembly/ala_holkki_4.ipt | 345088 | 1AAZ7W2yKymYpfD9MTAmdtdEVDvVEMBYe |
| Final+Assembly/ala_mutteri_1.ipt | 116736 | 16uvo5wMrt8RBOzd7S_YSmu1RB90mz-GQ |
| Final+Assembly/ala_mutteri_2.ipt | 116736 | 1sY7pxxm2UjwMTaI_RgNwhtEfLqHkLcTb |
| Final+Assembly/ala_mutteri_3.ipt | 116736 | 1sRm7EqXhBJiNY8S109aBkICFEhQmtlN8 |
| Final+Assembly/ala_mutteri_4.ipt | 116736 | 14cziB9SaLtC4fdRAgT4uB0sma17vBG0O |
| Final+Assembly/AS 1285 - M3(2).ipt | 133632 | 1ZFpAbfodgKVSd8Nc1RmgRQpGCpIg2-Yb |
| Final+Assembly/b1.ipt | 377856 | 1RY2Xs5K0rB2Sa5i79VpukIaWIbgM-8x0 |
| Final+Assembly/b2.ipt | 377344 | 1BoL8FZwBqtNtu7fs5xh5A49gkjyEgVRe |
| Final+Assembly/BAT1_ASM.iam | 134144 | 120mYIiZsylyrbYwVhGhJ_NDJ-vORso1d |
| Final+Assembly/Battery (7.4V 5200Mah 35C 2S) v3.ipt | 96768 | 1ueQWZHzTx2G5f-knwwgzVneYprYPYBab |
| Final+Assembly/battery case.ipt | 141824 | 1P1GRf1khgz1R2EeVWu5ZNGXyyVxLxp9i |
| Final+Assembly/battery terminal +.ipt | 181248 | 1h4SmvF4cyFtwjDRFDpnfKFK8ULRAzVbh |
| Final+Assembly/battery terminal -.ipt | 81920 | 1o6X5zOIqDF-QmWj8ed2P_gIiu0LA3cPA |
| Final+Assembly/battery washer.ipt | 86528 | 1OLxiTgM-4K2jFlULtxG3Ej_gp3Hlh-18 |
| Final+Assembly/battery_holder v2.ipt | 122368 | 1spPc6X21t9dRIthSdfu8hPqRCd1XRQHe |
| Final+Assembly/battery_limiter v3.ipt | 114688 | 1bwf2fSvSAtmzbaaQuDm-C-C9_1KCDidE |
| Final+Assembly/BGA234_055_750X1050_1.ipt | 80896 | 1WdWUskcMkUwviCMDFBOMgL9IIB8ApA0O |
| Final+Assembly/BLDC motor v2.ipt | 1125376 | 1RQZQps-M8uLlpvKqkhNn4IMf170rjuwz |
| Final+Assembly/BNO055-9axis-IMU v2.ipt | 255488 | 1FACqZO_u0X10XK8bj8XIlG_lFD5kFVXQ |
| Final+Assembly/BNO085-9axis-IMU v1.ipt | 253440 | 1ImZ1PUQimT7nucJnUWFcM2lKWNBAkgR0 |
| Final+Assembly/BOARD_ASM.iam | 111616 | 1AwYPCqiszdSMlhK2VcPWAQeCZ1SPqJHg |
| Final+Assembly/BODY-TSSOP.ipt | 121344 | 1n4nAktAO-3NJCVQ1kjFK3YutcehI1RtG |
| Final+Assembly/bolts.ipt | 218112 | 17HSJgrR9lILycd4af7pgleVuziJMRWok |
| Final+Assembly/BSS138PS v2.ipt | 168448 | 18eK4Sau9w5kuJyPv7NyeLTRmb2xkeDgZ |
| Final+Assembly/C0201_1.ipt | 80896 | 1QA1k2e2xwwpAASx9XJgB-oU_zbzvugHT |
| Final+Assembly/C0402_1XX.ipt | 80896 | 1ZQcoZiBWVIZta-xt9D_TwvCTIo_HV6rh |
| Final+Assembly/C10_ASM.iam | 81920 | 12qciSVypnmHloHnWCglcokfTxExVFMKr |
| Final+Assembly/C11_ASM.iam | 148992 | 1MfYDKRWspcePhuPOqGvKKYS9eHSdszcC |
| Final+Assembly/C12_ASM.iam | 159744 | 1LWtJkemfRN7eBgmx6bKYJdHff-IKTar4 |
| Final+Assembly/C13_ASM.iam | 148480 | 1PQuWkZsmbI9mkSCFNNxRClnDt5DosdQj |
| Final+Assembly/C14_ASM.iam | 141824 | 1UfsK_ywpjZ2U7WnNzleITYqZK4GxnAMJ |
| Final+Assembly/C15_ASM.iam | 141824 | 1YffaQQLRnwBWiCzpRH-dODzVbBAUkNBe |
| Final+Assembly/C16_ASM.iam | 141824 | 13vZswhBR3emF-ocJZL7NwRh9D8NWBJ7D |
| Final+Assembly/C17_ASM.iam | 141824 | 1hfk6bEc6mlhdlyDMaB0dr0nbT8ootod0 |
| Final+Assembly/C18_ASM.iam | 155136 | 1u6rsnCiUp2-WKDxLpyqQiYZANTyQpr8g |
| Final+Assembly/C19_ASM.iam | 79872 | 1XRNWVW1KCvYfBBlEe-MEvutE9lOZFyNz |
| Final+Assembly/C1_ASM.iam | 81920 | 1X50PtHfWOVnekGqrxFW49U5kmj72sBlq |
| Final+Assembly/C20_ASM.iam | 79872 | 1F6vYJOMNltZezW7AAoRvDy8pf9IIuI2- |
| Final+Assembly/C21_ASM.iam | 159232 | 1NoC3ix7RVJLUmd_35fgqVi9gzJ1CljZR |
| Final+Assembly/C2_ASM.iam | 81920 | 1q29cTW1XGWsozoLVfYH6RFtO1dNVOagL |
| Final+Assembly/C3_ASM.iam | 81920 | 15SKJxB1KamxU1WsHSOTpxHHmaw9WpEE0 |
| Final+Assembly/C4_ASM.iam | 81920 | 1BjCIaCQfy8bHIUQvuLuAgfNv_gOPA873 |
| Final+Assembly/C5_ASM.iam | 81920 | 1TMi5uI8uIufYtV0fs-cRm2hYbA9hq7RK |
| Final+Assembly/C6_ASM.iam | 81920 | 19N1KySjTrUebJzzLNStFYs3jh666YEzE |
| Final+Assembly/C7_ASM.iam | 166912 | 1wJFm0XZ2oWIppQogIKWu7dZ4L_HKjAjS |
| Final+Assembly/C8_ASM.iam | 166912 | 1rvbaUWyTpXAgHqHxmp6ktNmkB9xt4Mqo |
| Final+Assembly/C9_ASM.iam | 81920 | 14Cxd5gcWP8muZGVn7jGs2eVxrKjbiNli |
| Final+Assembly/CAPC-0603-T0.9-BN v1.ipt | 143872 | 1mKTAX2LO2sSxiiBIHJxdrZDVRvUW9tAW |
| Final+Assembly/CAPC-0805-T0.95-BN v1.ipt | 154112 | 18IlNiYtRBi8Mq57CanrDMzZvJVyxvmZe |
| Final+Assembly/case_holder_back_Original v1.ipt | 116736 | 16HEd27VFluAwlmY4LsD0xXBOvTuwd9cp |
| Final+Assembly/case_holder_front v5.ipt | 119808 | 1aQbxbU1v8mudZwXlp9H52uKWw5ARMbXd |
| Final+Assembly/CD74HC4050PW v2.iam | 113152 | 1F0jKTir53e47dKop1JMEIiE95hiQaq47 |
| Final+Assembly/CERAMIC_CAPACITOR_0603_H32MIL_ASM.iam | 169984 | 15wnkaGniHS4V02vHkhvw-0bKYW_VR58a |
| Final+Assembly/CERAMIC_CAPACITOR_0805_H50MIL_ASM.iam | 157696 | 1Vlh7KDZSUiD82nMeKRpY0N5i92hw8Nkf |
| Final+Assembly/CERAMIC_CAPACITOR_1206_H63MIL_ASM.iam | 151552 | 1LPaI3rIAeKvYidXli3VrSy33Pm_IGrNY |
| Final+Assembly/CERAMICBODY-10092.ipt | 82944 | 1Hpl81VBRIdXmf1UCU9QWUgP_FOoRn-BW |
| Final+Assembly/CERAMICBODY-137895.ipt | 94208 | 1YmH9W2HA7HjtE8yjmlRCLdAv2j5ExBRT |
| Final+Assembly/CERAMICBODY-14581.ipt | 94208 | 1KmPIJu9b5TI3gUpYFJ5fhHCEGfMA5koY |
| Final+Assembly/CERAMICBODY-22731.ipt | 82944 | 1kbLQ7TVUtg6INN9kQI_310ZJRWnrisyR |
| Final+Assembly/CERAMICBODY-89294.ipt | 82944 | 1slf4BO2hPreLtoW9VNZmmrpdStdjVOhh |
| Final+Assembly/CERAMICBODY-99373.ipt | 94720 | 1j70h2qV96tyWQ_mOBHFwYBHgzJu5JTxf |
| Final+Assembly/Chassis v2.ipt | 222208 | 1YtSO7SNGgwYNzlj96D63TzK8UuUhUxff |
| Final+Assembly/Clip for Cars.ipt | 225280 | 1UOX4xcMvJut5P6HqYuCPZcnPsoEuiXNh |
| Final+Assembly/cn1.ipt | 279040 | 11gqGSp3axdXmn2FQLUAc40_Cu8QL6BC3 |
| Final+Assembly/cn10.ipt | 250880 | 1_8R3kFVfRZlzT9asEnsDv_c07I9dxK96 |
| Final+Assembly/CN3704-1_1.ipt | 143872 | 1XJ5mZVKpdAntavEFS5Wl6tiovakD4zCa |
| Final+Assembly/CN3704-1_10.ipt | 140800 | 1YDemfUVRmWIP4nJtQYj1pznmNi-Ylo0H |
| Final+Assembly/CN3704-1_11.ipt | 139776 | 1j4M-wM2koQ_EVQ4f4lILXw_gsq_xdi1G |
| Final+Assembly/CN3704-1_12.ipt | 140288 | 1DdIj7H-XURIvi9PTL9pXMF9KP3ko5Jmr |
| Final+Assembly/CN3704-1_13.ipt | 139264 | 1bVeSOQGw8wn-EdZ_dbqLlw3T7V0s_pTQ |
| Final+Assembly/CN3704-1_14.ipt | 139776 | 1ktiZcBaaiOPb5oFPFaopz77ghFWKsbAd |
| Final+Assembly/CN3704-1_15.ipt | 140288 | 1_I_cY3uQGgfX38cPjsqieGi1SxsNDhcx |
| Final+Assembly/CN3704-1_16.ipt | 139776 | 1hsfDfNkzQ-sZJ4TFYAK36mN9sWjxah-D |
| Final+Assembly/CN3704-1_17.ipt | 140800 | 1S4EmkEjvYUQUbZU7nPTpzQ4MLsV9IVyC |
| Final+Assembly/CN3704-1_18.ipt | 139264 | 1i0QVJnZjEOub8BPqZkZ19cSPrzx88kHs |
| Final+Assembly/CN3704-1_19.ipt | 139776 | 1lnw6iC52c-5giD30QE5nCMCMnvpuxE3c |
| Final+Assembly/CN3704-1_2.ipt | 140288 | 1YG8MJRwHlAhOrDCbAMOMdU7sviCijEbQ |
| Final+Assembly/CN3704-1_20.ipt | 293376 | 1qTkawBGglrkjsIVt0278aIidKSAxvhKR |
| Final+Assembly/CN3704-1_3.ipt | 139264 | 1tOopIKadGEsYaisbwbYf57qdD3bos3cZ |
| Final+Assembly/CN3704-1_4.ipt | 140800 | 10Gv1ypKq-r3sAjapSVgv_rvnYw2fYe0u |
| Final+Assembly/CN3704-1_5.ipt | 139776 | 1DJainHr_v60Tqy-Whvn8sFwIqepUOzU8 |
| Final+Assembly/CN3704-1_6.ipt | 140288 | 1VJUZvPosLuWY_asELKq5pA6q2VwM9xyV |
| Final+Assembly/CN3704-1_7.ipt | 139264 | 1Eb8DpUKcOC7m2o6LnTXxuMBvXxEjzjw8 |
| Final+Assembly/CN3704-1_8.ipt | 139264 | 16b4rlOLRDB-J6p5p7VRdvb5sB7RcGRln |
| Final+Assembly/CN3704-1_9.ipt | 139776 | 1xsE4eTpl8vMyD8BQPyQ5spadswHIK0I7 |
| Final+Assembly/CN3704-1_ASM.iam | 242688 | 1AewNN-q8lKRhfQE4IOi4PhVEAfeyaMGh |
| Final+Assembly/cn4.ipt | 204288 | 1ktJtFnNZXz6h4A7IFU3d12D32Nw6NMkW |
| Final+Assembly/cn6.ipt | 265216 | 1MvdGwxsXSxZ_xtIFXoTUQGyUVlgXQZzZ |
| Final+Assembly/cn7.ipt | 286208 | 1QRPGXzxrK_HuyeeNPhnG52dKJznujuna |
| Final+Assembly/cn8.ipt | 249856 | 1syO_xmnc1irsrcsaJmOP2FTpnFRJ8Xzt |
| Final+Assembly/cn9.ipt | 210944 | 1cxLgb5EzVqfUiIYtorDnZDZ9JdcrPZRK |
| Final+Assembly/COATINGBODY-10261.ipt | 84480 | 1MCCpw__elOQqzySmmRgOd4fvF16sTkGW |
| Final+Assembly/COATINGBODY-22900.ipt | 84992 | 1LHGUG4DlxxJahb6gySqIDpnN4xos3SsE |
| Final+Assembly/COATINGBODY-89463.ipt | 82432 | 1O1UKyn_d0hg6TvYZmtvZZnfV22IqcypI |
| Final+Assembly/COAXIAL_CABLE_WIFI_LEFT_P3526.ipt | 154624 | 1-dGjnN-nSR9TyRL_Cmgwfy89DXVD_QWS |
| Final+Assembly/COAXIAL_CABLE_WIFI_P3526.ipt | 125952 | 15X1hXJ4_ARQ4SYGuY3EKga1zaZrVBGMY |
| Final+Assembly/com_but.ipt | 112640 | 1mVmIztVNUuHGVRxNGx4uGPBQ7hm0kaI8 |
| Final+Assembly/com_top.iam | 98816 | 11kHc6mRmj__mF26Ek4w3rnhy7ClPFHjV |
| Final+Assembly/Component8.ipt | 58368 | 1imrjQ53nMXEgor4PKtOLkYg3Nm9XxLta |
| Final+Assembly/Connecting plate read and Front v7.ipt | 183808 | 1rLNoxX1RtMzY6rD51LNqTVDBIgkA4uZK |
| Final+Assembly/Connector between rear end gear cover and chassis v1.ipt | 132608 | 1OPwrEwXg2mIikvc0OepUWkRc944su4DX |
| Final+Assembly/Crystal_XTAL3215_32.768KHz v2.ipt | 130560 | 1471bm0qx2E54qKKIX7byDmAU6d61euuA |
| Final+Assembly/CYLINDER.ipt | 86528 | 1ES6IeOiGphc9K7QkeqKZ0dhkaSu6cTKd |
| Final+Assembly/D1_ASM.iam | 111104 | 1bGNmtQyapQ_Mbl0EazGPDOtwIzXchfdL |
| Final+Assembly/D2_ASM.iam | 113152 | 11wrSfxDg8RuC6XgQp0Luo_2lcURJ_IrU |
| Final+Assembly/D3_ASM.iam | 111104 | 17QQ4Rtg-83UnzXQa__od3mt4mEDJjAm- |
| Final+Assembly/D4_ASM.iam | 113152 | 128zCfp-Zcm8uZ0MmN1qtoZFzAwG8Yinl |
| Final+Assembly/D5_ASM.iam | 111104 | 1YBjigNJpt1atSsEQ9iky9xNnlzZWYzem |
| Final+Assembly/D6_ASM.iam | 111104 | 1MToEqp86scbHkQ9qLGE_kpXdaNbyYXuJ |
| Final+Assembly/DFN2X2-8_1.ipt | 81920 | 1ZobmQhfeP_htY_6eqpGQyVVxHApMWZi0 |
| Final+Assembly/Driveshaft.iam | 402432 | 1Gda7Eq3DhGFDs4_hXTCt0xchwp3iKQ4w |
| Final+Assembly/ENCAPSULAMENTO.ipt | 291840 | 1ScNQQelpz7Z2JADYV68XrrP2gP1coziF |
| Final+Assembly/EXTRUDED-133758.ipt | 82944 | 11s0eXw8vl5vVk2H-uSm7a6cUiPae5q20 |
| Final+Assembly/EXTRUDED-133955.ipt | 82944 | 1-kh5x4cRO2xgImZRKBYgnf_3j7V9e8pv |
| Final+Assembly/EXTRUDED-139388.ipt | 82432 | 1hudwLflgIkmCCzTJlqZWpM0umZJePKtD |
| Final+Assembly/EXTRUDED-139585.ipt | 82944 | 1CEOgFuLeC_UpsAERT8WslIItLPo7Can0 |
| Final+Assembly/EXTRUDED-139777.ipt | 82432 | 1a7ttF-78FSbYKhScgizeIjSJtLjV1Lap |
| Final+Assembly/EXTRUDED-48068.ipt | 81408 | 1N7sGiGwohjxHhIHSG8wZsi3Ps5yV6XNg |
| Final+Assembly/EXTRUDED-48260.ipt | 85504 | 19ADNFn0asUXA6PrWwBZqskzhRIsr7Vpn |
| Final+Assembly/EXTRUDED-48591.ipt | 84480 | 1q4b5xnv7Fj-jlrHjZt7ANhubBWFUPsOJ |
| Final+Assembly/EXTRUDED-99736.ipt | 82432 | 1lytVyLQ4zkaMBgbVpk18vd2C3iRvU2vc |
| Final+Assembly/EXTRUDED-99933.ipt | 82432 | 1e153M7Zbln088A6JbH-VG3I1maptnkKo |
| Final+Assembly/FID_40_80SM.ipt | 105472 | 1MEHFR0iknCeOjdvX_RGQaNXZ7R8jxVrk |
| Final+Assembly/Final Assembly.iam | 15650816 | 1xrk5prVKWkkt3Px0ReYfaXcWM575JXLE |
| Final+Assembly/Final Mount v5.ipt | 572416 | 10ES0vYsirjVd1zCQalhs7mQCx5rPFL6z |
| Final+Assembly/Gear cover Rear end v2.ipt | 224768 | 1XYR5bMcv6vZXaGUqHFWeYkUG7g60W59D |
| Final+Assembly/Gear.ipt | 304128 | 1GEAqg1HWewJJOc1EswNL2dTefY8w9ePc |
| Final+Assembly/GROGU_MODULE_BOARD_ME.ipt | 219648 | 1VhH2lMOnQzf0rFjGyEa8438J7spCKVLJ |
| Final+Assembly/HOLD_21700-3P-68719_ASM.iam | 154624 | 1NszKgR5vEV2egjxzrmKMOwmbrPcxk252 |
| Final+Assembly/HOLD_21700-3P-70059.ipt | 481280 | 1yU0imcxdStDKtR8s_7KO9582STw-LEFP |
| Final+Assembly/HOLD_21700_CON.ipt | 116224 | 1J5VyonQMo4zcONDXU4X1hFEXm3MtCScx |
| Final+Assembly/IMU BNO085 v1.iam | 326144 | 10lL9CFJUW17eWJ4gB4BpRKPLMA-J0b6d |
| Final+Assembly/IMU support Version1 v16.ipt | 138240 | 1NfMb05vYk8KVRQ5nqoTm8rm35iKNDJMM |
| Final+Assembly/INA1_ASM.iam | 89600 | 1edORyA_CYSRA-bpklWDksHD6dRmcEfut |
| Final+Assembly/IntelRealsense_D435_Multibody v3.ipt | 931328 | 1BEC6bxLCh69JHPw3cq2EDPWA5ALShoQI |
| Final+Assembly/ISO 7045 - M1,6 x 6_ - 4.8 - Z - ISO.ipt | 184320 | 1aWPMFOLnXnQRzgOj3afmhxD-pjecAD2U |
| Final+Assembly/ISO 7046-1 - M2 x 5_ - 4.8 - H - ISO.ipt | 154112 | 1raCw6_lw66bNPkb1UVPtB1yd0o08asHR |
| Final+Assembly/J1_ASM.iam | 154112 | 1cwlATjVt1khkCsoEKekfDqqSFlWJ-WiS |
| Final+Assembly/J2_ASM.iam | 154112 | 1RbFE5RtvJCxp7SdL_tNJvj-Yi3HMwpJB |
| Final+Assembly/jp1 kon.ipt | 1043968 | 1Uwrz9HrY_hKxYhMDhNF02uhcYN9VJpdT |
| Final+Assembly/jp1.ipt | 138752 | 1AVKk1yZM_L53LpRjwIb_6Dtw-cyI3JcE |
| Final+Assembly/jp2_2 pin.ipt | 143872 | 1tQiYVasN6O_v5z5GQfkF01i0RXmmVYum |
| Final+Assembly/jp2_3 pin .ipt | 174592 | 1iAoXIwvlKJwpeBxNNAC7jr__IrOS_75- |
| Final+Assembly/Jumper 1.ipt | 194560 | 1spytLeIjoNPhAqXyMTSrlvMDQfSzdojT |
| Final+Assembly/KEY-6X6X8-0001.ipt | 179712 | 1GIoircnn8Wuqs17vi7YpCe_gIK3E87Fi |
| Final+Assembly/L1_ASM.iam | 124928 | 1i7Di3gy02yXI3jAMEIix3ERpPH21HV-d |
| Final+Assembly/L2_ASM.iam | 91648 | 1Ns7oJ4nuBmAkwYH5sSvyeSCTXm_6Fhy4 |
| Final+Assembly/L3.ipt | 146432 | 1TQ0YA_y6-09BT_bmc--4zacJYczf9tod |
| Final+Assembly/L3_ASM.iam | 124416 | 18vU1wHWBEXk9jCEGBFRXeSXzviL9NwUY |
| Final+Assembly/L_2016_1.ipt | 82432 | 1BvVLFqyjB8tPwycXCbz2L-jQY5GbuEPJ |
| Final+Assembly/L_MAMK2520_1.ipt | 82432 | 1Vxz9Sv_sa7ostEaMhBR1fpQbz2Be9cqb |
| Final+Assembly/LEAD-TSSOP.ipt | 97280 | 1uj0O-T2BpTJAmA-Isar7i8EE3JsqHVje |
| Final+Assembly/LEAFSPRING-P3767-CG.ipt | 294400 | 1OQtzsBAcMbF9VQ_n3iUmsncAp37eJOY- |
| Final+Assembly/LED 0603 single color v1.ipt | 148480 | 1FAFOIEDlOy8FB4tIfu3k5TBWjrZlRDQ0 |
| Final+Assembly/LED1_ASM.iam | 84992 | 1F2i2EaMijdSgw_3ZSZnd2yUBnhttbRpu |
| Final+Assembly/LED2_ASM.iam | 84992 | 1EJzBqvHXrQf0B7-83qV4kX_cESVqUoZd |
| Final+Assembly/LED3_ASM.iam | 84992 | 1tFASSXStS5HQMUWgHDPkTCBUqa_G0ASd |
| Final+Assembly/LL_VENDOR_DATECODE_TOP_SML.ipt | 281600 | 1ipL9eELp36x6qSZARXAW57NASp4oG0MZ |
| Final+Assembly/LOGO_LABEL_699_PPID_0050X0050.ipt | 213504 | 16MssUKr7t0rb49s00PZThugtdER5v53p |
| Final+Assembly/LOGO_LABEL_PPID_0180X0050.ipt | 206336 | 1X3mUs-viTt6-xWUBtmN8_80aYvQzVQa9 |
| Final+Assembly/LOGO_SILK_180_I560.ipt | 81408 | 142Q8YHcEh-YdNEGUwdh6LqMMyOMbIoPl |
| Final+Assembly/LOGO_SILK_HF_I0185X0120.ipt | 109568 | 1Tl_sX6nAInnHlA9c0Mb7JamnThEV37An |
| Final+Assembly/LTPT025C.ipt | 89600 | 1et-evDWFTbExX7CuVL0SWwb-eKVuxok0 |
| Final+Assembly/LTPT071C125D.ipt | 86528 | 1tq2KbuGhcT7Yv4ywgv5PPkGJxxFeoY39 |
| Final+Assembly/LTPT089C125D.ipt | 86016 | 1tUm4egkhc8Em88YlxezVtBH_B_tpllza |
| Final+Assembly/M1_6_0_35PITX4MM_MACHINE.ipt | 445952 | 1I6dMlLTvpQVe2tRdKVVfq81hFKZC6EMk |
| Final+Assembly/M1_ASM.iam | 95232 | 1TOUI5orUeGbdbo2wscriYFaJyrCiMaOf |
| Final+Assembly/M2 6mm Spacers v1.ipt | 89600 | 1ZKQXygWq7M3ymNDJLwMOL096g4sIv00q |
| Final+Assembly/M2 8mm bolt v2.ipt | 384512 | 1HSQEw8YbiX218n2tLG28VCJJbOGgfZ8l |
| Final+Assembly/M2_ASM.iam | 95232 | 1apnlh8pB0zPrvGSxSWMmUm5NzbckEE0V |
| Final+Assembly/M3 10mm bolt v1.ipt | 442368 | 107yTFDHZVTkWvW-P8uHfr7cJPG1ygIjy |
| Final+Assembly/M3 10mm spacer v2.ipt | 89088 | 1hD9-MYvZ-iqctyJrD_Rv1rgN4W7DvxFG |
| Final+Assembly/m3 bolt v1.ipt | 2744320 | 1vX2Jzt4JSmksQ_dEOaCt6JwM3TMi69ib |
| Final+Assembly/M3_ASM.iam | 89600 | 1KTl5XM2cX_FT_sMNA0xA6js7OUaWKjrv |
| Final+Assembly/M4_ASM.iam | 89600 | 1GBDzpuxfUHl4JZ52fAqooGGT8YD6ZvHS |
| Final+Assembly/M5_ASM.iam | 89600 | 1j_gZjPLcuJruYft8KO9Pzeqpy-6nI1Bv |
| Final+Assembly/MB1136 rev C.ipt | 1147904 | 14pD9sFqFcZ2br6gDzprYxMde1Y13tiqk |
| Final+Assembly/MECH_RECT_01000X00790_HOLES_C_AF0.ipt | 121344 | 1GaId7QvC54GcuAB-JUBNRr8HPqK4kmjs |
| Final+Assembly/MULTI_QFN020R_P050_0025X00_GREY.ipt | 103424 | 16i-xA8hi5rmNQYlTu49HxLJUfYB5ciSJ |
| Final+Assembly/MV28002_FL.iam | 580608 | 1QF2ayCQV1HxOTNlZWE85wnXLsMXyDnBG |
| Final+Assembly/MV28002_FR.iam | 799232 | 1OpfaH3bOHihkLbBbA5Ij6NbzItQdFpZ7 |
| Final+Assembly/MV28002_RL.iam | 592896 | 179DiL8S5SZScsqP8DANixduOyv54oRUJ |
| Final+Assembly/MV28002_RR.iam | 800256 | 1udCl4O8N3LtWhNDazG0YFzowCExLi05T |
| Final+Assembly/MV28003.ipt | 186880 | 12I6C_au6zg850vqp0obAjgKz0VlMr7LM |
| Final+Assembly/MV28004.ipt | 184320 | 1N5BU-ErLHY2afGmtaHzcpHY5Ljvf4II0 |
| Final+Assembly/MV28005.ipt | 156160 | 1LcYdhRxJ__n7U8Op2aSqo15EI_6G_TQu |
| Final+Assembly/MV28006.ipt | 150528 | 1BNIxK0aEEWKcKLGbbODKxvO4Db0t31bD |
| Final+Assembly/MV28007.ipt | 181760 | 1TQbGSOq7fHLySqOrZc0szsix7rZXdXbx |
| Final+Assembly/MV28008.ipt | 112128 | 1W6Dst8JG8zKS88S1ozUozBJh9FXEamwR |
| Final+Assembly/MV28013.ipt | 301568 | 1orYCbVHMS5aYlPP1PGE5SvUttD6Gn3Mr |
| Final+Assembly/MV28015.ipt | 177152 | 1nyNIt0qF7cTUVcSjg1MUE0t8vO4fVM76 |
| Final+Assembly/MV28016.iam | 496128 | 1jLfmQtb3dZ7OwhCdZ-o-QA4c2ROu3Wvo |
| Final+Assembly/MV28016_1 (1).iam | 491520 | 1X4mU_Jl6tXkGmyxgEXZbt9aL5JJr9G4d |
| Final+Assembly/MV28016_1.ipt | 398848 | 10nfjWqQ28ZpO0yRnugpilUcNNjpPFZ92 |
| Final+Assembly/MV28016_2.ipt | 489984 | 1mCmxlZDD_i-pqTnwbVRYkRbInmeRdiBZ |
| Final+Assembly/MV28016_3.ipt | 217600 | 1Bdw_kQyaxycZKVCQm733X5RQJICVPcKW |
| Final+Assembly/MV28016_4.ipt | 240640 | 1yZcnEaSaFPHyGfg4Jv1p-Kwp9y1XO0UQ |
| Final+Assembly/MV28016_5.ipt | 84992 | 1JQMy77ctlP_lwG5IyLJDLXnc614mjNye |
| Final+Assembly/MV28017.ipt | 210432 | 1Pga2fsnRsbBapn0b51oIEWEY5HD5cORS |
| Final+Assembly/MV28017_C.ipt | 208384 | 1TOchBdrixM0jD8kfxclWhgkupXB5BJM8 |
| Final+Assembly/MV28018.ipt | 188416 | 1O9vjvEbhzC6IfPFn1TSthVJTGlR85__6 |
| Final+Assembly/MV28019_A.ipt | 130048 | 1ewDCVYsbnOfvfmw3tMYY-Unktnd-hsDq |
| Final+Assembly/MV28019_B.ipt | 132608 | 1d2Tjflg0S1CVsRZvZTB1Wly-fUeX_Dkv |
| Final+Assembly/MV28019_C.ipt | 136704 | 1C6aXlzZugCrDvzU2VAgMVE8ig9NnmqbH |
| Final+Assembly/MV28019_D.ipt | 121856 | 1I_0sqyoK_FEsS5P6zdTNbGn0--QfzJPt |
| Final+Assembly/MV28022.ipt | 151040 | 1VA-WexX3Viy89ISV8Kf_bLfH6aPVKf9Q |
| Final+Assembly/MV28023.ipt | 137728 | 10LPYHhwAnr9ENEGoQfS5SMfJiDik8XNk |
| Final+Assembly/MV28024.ipt | 84480 | 1eIFdqrVgfjTAd1IPx-t7UbQnuKBDxSXF |
| Final+Assembly/MV28026.ipt | 94720 | 1HZCmkf6O6PwbnHJqKba6H9K1ApHCni0U |
| Final+Assembly/MV28055.ipt | 4207104 | 13SJh8O9t8X_sV1mryQyRW1IR-b1Y2dzI |
| Final+Assembly/MV28055_B.ipt | 4186112 | 1vPA11PCGSqaut-bw_c5zkoUNAczV8TmL |
| Final+Assembly/NAND_BGA272_1.ipt | 80896 | 1duYETARFdpteFwI91TGKYRfrlKejCIpp |
| Final+Assembly/NUCLEO-F401RE v5.iam | 1209344 | 1i6K57YX5XxCUovB7qSBLH4HLqsQxQGuc |
| Final+Assembly/NVME-M-2_ASM.iam | 329728 | 1V7T17jFIukekHVa-ExOqyM11hVC2VSW0 |
| Final+Assembly/Ohjaus.iam | 217600 | 1BzzO9rvNizGQQo41OBcxhuzeoKKizEQl |
| Final+Assembly/OPEN_CASCADE_STEP_TRANSLATOR_6_.ipt | 235008 | 1mfZx89_t9Df3z_h8t8m4SYquQ2vowOCm |
| Final+Assembly/P3526_WIFI_ANT_LEFT_ASM.iam | 177152 | 1LjtToFXxjHxRlK0RiT78iTDEILhhj6on |
| Final+Assembly/P3526_WIFI_ANT_MODULE_ASM.iam | 172544 | 1pDxE9tbj2sD6T498WDRhNxd32YmmCLTy |
| Final+Assembly/P3766-P3768SKU4-P3767ENVELOPE v5.iam | 5223936 | 1-AK4hr66srdPzEAxWjq210SqmZ3Ra7k8 |
| Final+Assembly/P3767-GROGU_ASM.iam | 177664 | 1FZ1vzkCSn11aYlCGjWYkz1tykz35Et66 |
| Final+Assembly/P3767_ASM.iam | 838144 | 16jRjuKEqtakKNBeMtqXarh6bDLaLi-ip |
| Final+Assembly/P4M8A_VA_20220418C_1.ipt | 630784 | 1yeyYeWs0roSvePW38_60ujskcDK1fpPS |
| Final+Assembly/P4M8A_VA_20220418C_ASM_1_ASM.iam | 461312 | 1ZoIAZ6FfyP3UZEznr7roeshGRzAIZKnb |
| Final+Assembly/Part160.ipt | 167424 | 1HKoL0bH-O4_L6LQOTE-yJaeF-SsasXaI |
| Final+Assembly/Part700.ipt | 213504 | 1mAUBInKbVm2ie85T_8wx3OAgUoCbjlvR |
| Final+Assembly/PCB_ASM.iam | 1007616 | 1EqzWLI4lqE9p6YgXdg2830myMyxwEGrp |
| Final+Assembly/PDB support v4.ipt | 85504 | 16TwriSksSLDy-kJNRrAjH4y-JAq5nGS- |
| Final+Assembly/PIN-1.ipt | 113664 | 1n58uM2JGchzYqK0lpW3aTz7AIcJsojDF |
| Final+Assembly/PIN-2.ipt | 184832 | 1R2DgNbYNT9MIXpgcOszABFevlyEhyKXx |
| Final+Assembly/PIN1-10484.ipt | 264704 | 15j8fBEkCCLfb3rNrAzmOgGxK9etsfh6_ |
| Final+Assembly/PIN1-134224.ipt | 222720 | 11A9XCRhnXe6ZjmsWUZsHNe5H3O15TfJq |
| Final+Assembly/PIN1-95074.ipt | 254464 | 1ig0ETwlEXv9qAR_lQbnEXGJgljP_rTSI |
| Final+Assembly/PIN1BODY-21692.ipt | 100864 | 1ABZY6eYfZSw--vu2kRb5qAmQG6DpkgiN |
| Final+Assembly/PIN1BODY-88276.ipt | 96256 | 15vwKSbcTzYP45wZwN11uGMw1_pQabCpR |
| Final+Assembly/PIN1BODY-9074.ipt | 98304 | 1epVpgqdV61d6vf_Os733QQz_Sk1ioc0T |
| Final+Assembly/PIN2-12498.ipt | 248320 | 122k0aW7YqIRjytouPc70l06l7HqbD4O5 |
| Final+Assembly/PIN2-136062.ipt | 208896 | 1Kx1U-YWcCFEkpk21Z3-mr4DPeOPrPjOi |
| Final+Assembly/PIN2-97213.ipt | 232960 | 1pcaW-CLa7F2xATK-a4aGjz-PgT_M1eNW |
| Final+Assembly/PIN2BODY-22195.ipt | 95744 | 1spbYWaUrm9pPmj0qEv2xFDTyDBZaEqhN |
| Final+Assembly/PIN2BODY-88785.ipt | 90112 | 1b1dtrpV1LZw0woqZWqntdXyhCw7A6BCS |
| Final+Assembly/PIN2BODY-9583.ipt | 92160 | 1I2hHKeQmzXyvr9j5p_jjGSb4qqfLxK3E |
| Final+Assembly/Power Distribution Board Component v3.ipt | 217600 | 1wcEdDFGfZyOiDYYOF97hV8zK5rMJTuud |
| Final+Assembly/Power Distribution Board Support v6.ipt | 109056 | 1rItYKyMd7obS_IXmjGZnYZbo_efXYc5f |
| Final+Assembly/Printed Circuit Board.ipt | 159744 | 1XyhoecD0SNdFpvsZ75z11NJrU2ewLZMI |
| Final+Assembly/PSM1040_SERIES_SMD_MOLDING_INDU.ipt | 162304 | 1Uyl0EFlUhPViHO9DZuvMjdgQRrVZ2lsm |
| Final+Assembly/Q1_ASM.iam | 81408 | 1g_wXUAlRt9kQVSJDrNojpQF05Jo5o6kW |
| Final+Assembly/Q2_ASM.iam | 81408 | 1Ne-00e0o60WJHmxmgwU6Az-Jv6QGSB7- |
| Final+Assembly/Q3_ASM.iam | 81408 | 1IvqhKuAQJtvg3SnpKvu9hD3kXQNCFsxP |
| Final+Assembly/Q4_ASM.iam | 88064 | 1GJwoRO5mVJFi75gJ73Hm8WgKAVH0X00w |
| Final+Assembly/Q5_ASM.iam | 88064 | 11cVuCIYFzqprCBrYA-y6Jx4ZzNX8AZin |
| Final+Assembly/Q6_ASM.iam | 88064 | 1QFU4010CCZsN8n0NaGgMVwJ3p_KHwJZq |
| Final+Assembly/Q7_ASM.iam | 88064 | 1vLRGtaiPZqi6Oc5DoyLvAS-uKCGnL5mk |
| Final+Assembly/QFN020Q_P050_0030_T018X018.ipt | 210944 | 12HSJd9cJ4DE3WqPpu8SPqVhz7CYNTQAK |
| Final+Assembly/QFN6_2X2MM_1.ipt | 81408 | 1OcTQ_hDIQYKrfPkq32ZqQLFTbB0XVCPK |
| Final+Assembly/qwicc v1.ipt | 265216 | 1P0q9p-ZSp6sivN79B336R7pcG7aaA_lM |
| Final+Assembly/R0201_1.ipt | 98304 | 1dv2FIYBowk25q1O_d3gaQqJMU-vZdyG4 |
| Final+Assembly/R0402_1XX.ipt | 80896 | 1v4W_SM4v9yLIgsQCPl-5KEiBVUWEWvBs |
| Final+Assembly/R10_ASM.iam | 103424 | 16RDAjiDFpMlqKOBtOLrscfVN8o1H6IWt |
| Final+Assembly/R11_ASM.iam | 78848 | 1rQl6fuOBdxu0-Vdi90aWYrCP1PT9duO5 |
| Final+Assembly/R12_ASM.iam | 78848 | 10Gjn7oMlQj9J5u8P-ADH6IgEtlMaLgko |
| Final+Assembly/R13_ASM.iam | 81920 | 1p_WF9EPg8qa0hfuRt1OqN0kFJexV0IIU |
| Final+Assembly/R14_ASM.iam | 81920 | 1kEaCB5ucMVZL8FGjYS4XTb2-3IvxO6IJ |
| Final+Assembly/R15_ASM.iam | 78848 | 17tzQzj195sLjIvE759z6GhM1wWXWcvSl |
| Final+Assembly/R16_ASM.iam | 81920 | 15gfu1R5WjFeGS3kkE8MBSOQvBzedPZDH |
| Final+Assembly/R17_ASM.iam | 81920 | 1BvCg0U_IYM451T9QqQphn-3O2KEQ-5cz |
| Final+Assembly/R18_ASM.iam | 81920 | 16xKg6vBCDc7ioIUZLfcfknuMrjGTob75 |
| Final+Assembly/R19_ASM.iam | 103936 | 1naCkA6hU96z5AXs-DIJqjJg9tDumGrSx |
| Final+Assembly/R1_ASM.iam | 81920 | 1__mu6-wzIF3FYP5e447NrD1XpFRzwjul |
| Final+Assembly/R20_ASM.iam | 81920 | 1L51LOEmwWuHR2MzPrgIQuPHgwkNkKMbR |
| Final+Assembly/R21_ASM.iam | 77824 | 1JAEO1D3xWFx9eZBt3tpT6HaNUgZ-kOwX |
| Final+Assembly/R22_ASM.iam | 77824 | 1Z52wohKLW2q0M0asQ4f8_3u5UB2kKiX7 |
| Final+Assembly/R23_ASM.iam | 81920 | 1lMBcoDaqx9h9AnVrLlX3ltGFnWNZSLd9 |
| Final+Assembly/R24_ASM.iam | 83456 | 1li0PG8j09WdNafoqGtgt7Bxzk-beLPNN |
| Final+Assembly/R25_ASM.iam | 75776 | 18Z-JDJ9RGhAqBqwdM_z4TXUiwnPuKweG |
| Final+Assembly/R26_ASM.iam | 81920 | 1JAcy_0VuK04s8sDHJ6LRXOHRU1h5dobu |
| Final+Assembly/R27_ASM.iam | 81920 | 1Jbg4q2nk-UTP-vm76t97vx4xtbATTqhV |
| Final+Assembly/R28_ASM.iam | 78848 | 1pAjlwQKHhiM0H0H39C0JZZQ_7jNQB54R |
| Final+Assembly/R29_ASM.iam | 81920 | 1Ly7VK5kyPNA3Sn8ojQSyQRQEb_k2Z5Uy |
| Final+Assembly/R2_ASM.iam | 81920 | 1jGGcDBd4oMxyiOAn2OqGiecpE1k05T21 |
| Final+Assembly/R30_ASM.iam | 81920 | 1d-OC_jUz1f8jxjD6G9MaaplzMcuRdne0 |
| Final+Assembly/R31_ASM.iam | 82432 | 1F4qBw0OUhKJc_YLDj4RTrt3tesmu8O20 |
| Final+Assembly/R32_ASM.iam | 81920 | 1ZzcXAU2_sBS6BIx1t5kOX-eOYpMnhmEL |
| Final+Assembly/R33_ASM.iam | 81920 | 17GQDkdK7dqp0enZJ_Q8ruMZkyk5sGrYw |
| Final+Assembly/R34_ASM.iam | 82432 | 1WTg6e5YxcbZdzB9wuIhHAQ_PNS1XQKfZ |
| Final+Assembly/R35_ASM.iam | 82432 | 1WL7s8Hu06iw47tpOQxidyMCajPxRimAO |
| Final+Assembly/R36_ASM.iam | 81920 | 1SDz8s6j2tRiuq6lWdpqvJw6xWR7rJNM6 |
| Final+Assembly/R37_ASM.iam | 81920 | 1cHBaSdEprN0jGnI0L3RDFVtSUyu4U7ca |
| Final+Assembly/R3_ASM.iam | 81920 | 1hnT7qQqk81tFu9n60QSUIbBTsDKcy6DS |
| Final+Assembly/R4_ASM.iam | 103424 | 1-YFB6RHniD0pB6tlegL-VO6qoTo_x2l3 |
| Final+Assembly/R5_ASM.iam | 75776 | 1bh65z64KyObsFpJFQGugtj2VJgv_s3M5 |
| Final+Assembly/R6_ASM.iam | 81920 | 1qSL01t_ac11ywiZDrUQ7gWXcwR_L-szr |
| Final+Assembly/R7_ASM.iam | 79360 | 1fNXeJtfMkgBwGEt0aSG427_5ctWcYoAp |
| Final+Assembly/R8_ASM.iam | 81920 | 1gGkFQWeKg3wfOQkUrLz88Z5KAkRV_MnL |
| Final+Assembly/R9_ASM.iam | 81920 | 1gNzBTnbgiquAn_pCuog2yhJERhho5WmM |
| Final+Assembly/Rear suspension pole connector v2.ipt | 136192 | 1XB_myQ1Tg-HUsLD58YDR9lGYzgi-zoTE |
| Final+Assembly/RESISTOR_0603_ASM.iam | 83968 | 1gTM2xxsYn0RHILrmQfdjQKp0qbK7fc_k |
| Final+Assembly/RESISTOR_0805_ASM.iam | 82432 | 1RcJmgXqK8n7iaZsFLBnDJ2mt9-W0iCx2 |
| Final+Assembly/RESISTOR_2512_ASM.iam | 81408 | 1z-4ie9WyAqEm3Cq1FuPdjUjyOVbI_nhy |
| Final+Assembly/runko_1.ipt | 168448 | 1o9GhsmFNV0MpNiLTS9VQZhdQraWSKjID |
| Final+Assembly/runko_2.ipt | 168448 | 1mUmX_MRLxix5n20MdHknW2mCOz79_E6e |
| Final+Assembly/runko_3.ipt | 168448 | 1Idvd8D3xyQRf4eYaMbI1pfK90nJidRwH |
| Final+Assembly/runko_4.ipt | 168448 | 1wWRwKizu7N4IdMY2vOgLQL1fJzF3nIuI |
| Final+Assembly/S1_ASM.iam | 130560 | 1xMApTZtmdRAvz97S5oKViO0V1A3qXRpF |
| Final+Assembly/Screw_ISO_10642_M3x12_A2 v1.ipt | 536064 | 1SpI4CJXKfRWfnJT_471kBjPJi7Tr4hd8 |
| Final+Assembly/Screw_ISO_10642_M3x18_A2 v1.ipt | 707072 | 1VEjGrFr7ey9_NhAjEgHXdtIky741pQEk |
| Final+Assembly/Servo Connector .ipt | 122880 | 1ysMcIj9OfHkdPYDGiH4U-ymjFUu75gEN |
| Final+Assembly/Servo Connector 2 v1.ipt | 134144 | 1pRt_FAqsC6LfnSJ4NyhghFdQCGFmPl0Z |
| Final+Assembly/Servo connector part 1.ipt | 699904 | 1AkYzSVj7peQnb99pzuZKe4KCNhBbAL_A |
| Final+Assembly/Servo Motor v2.iam | 186880 | 16vNAPADsxsYnfE-Xqejc9lpFraqfnNeu |
| Final+Assembly/Servo.iam | 191488 | 13oxPTT8rLJITVh2PegswtPAbur3yeLiN |
| Final+Assembly/servo_fixing v2.ipt | 98304 | 1dPKMFGSK0deHraqg8RlyDRk5oW2DBKaG |
| Final+Assembly/skf_bearing_w_627_6-2z_2.iam | 245760 | 1xvy3gaipeAjISJAkHOQR9Pn7NabsZEFa |
| Final+Assembly/skf_bearing_w_627_6-2z_2_01.ipt | 170496 | 1qIcwKRJLY_AOtDKBQodMtjFwpaKva_Xs |
| Final+Assembly/skf_bearing_w_627_6-2z_2_02.ipt | 139264 | 10IOlsCH4miH2eKR8E5W-YEPuos7rDVJS |
| Final+Assembly/skf_bearing_w_627_6-2z_2_03.ipt | 113152 | 1ePT8VXLpUlwiyCv59meX6SSZoOiL23ZZ |
| Final+Assembly/skf_bearing_w_627_6-2z_2_04.ipt | 119808 | 1yapx2VHTqLX9GVVzDwZlYjH_aDsZHtR- |
| Final+Assembly/skf_bearing_w_627_6-2z_2_05.ipt | 178176 | 1hFUjtNg99Ly2MeeNoNn1RwtNC2jySzFo |
| Final+Assembly/skf_bearing_w_627_6-2z_2_1.iam | 245760 | 1145hMHWHkFP-Jydm4OIYotVg7vBGUm2H |
| Final+Assembly/skf_bearing_w_627_6-2z_2_2.iam | 245760 | 10__HhdzXrsJXm2clJC8y_ZFOKRh4EkhV |
| Final+Assembly/skf_bearing_w_627_6-2z_2_3.iam | 245760 | 1CU2JkmraI14oTq68EZYPJp2caK-h0-Af |
| Final+Assembly/skf_bearing_w_627_6-2z_2_4.iam | 245760 | 1cgWGrlmTy0gYamk2uBeTsW9MBUIZdxJa |
| Final+Assembly/skf_bearing_w_627_6-2z_2_5.iam | 245760 | 1x7mZ5bhFRXmRf-f-xl2xNStxfqPIupcz |
| Final+Assembly/skf_bearing_w_637_4_x-2z_2.iam | 261632 | 1SiJ-yMyMbpbc1P_m88MwW8jLCymUElnA |
| Final+Assembly/skf_bearing_w_637_4_x-2z_2_01.ipt | 171520 | 1_xeNRtVcFWPI-yyNzp15tnQ5yYKpcP3D |
| Final+Assembly/skf_bearing_w_637_4_x-2z_2_02.ipt | 143360 | 1WG_SIA8x_txE7X8poUdm_M8f4DUwL6FZ |
| Final+Assembly/skf_bearing_w_637_4_x-2z_2_03.ipt | 115712 | 1X4VSCy8K_-D8VmlfRXZs3pphujJWyjzU |
| Final+Assembly/skf_bearing_w_637_4_x-2z_2_04.ipt | 122368 | 1-7Jss8fBbJwXmIf043eSA8X1A2Lq9nqD |
| Final+Assembly/skf_bearing_w_637_4_x-2z_2_05.ipt | 173568 | 1p7VqTz5OuF1nU0k3Z3tc51ucl1Mq1AtE |
| Final+Assembly/skf_bearing_w_637_4_x-2z_2_1.iam | 261632 | 1aCJS645ShUFM0G4BP9AC9MoP0aMY4bH1 |
| Final+Assembly/skf_bearing_w_637_4_x-2z_2_2.iam | 261632 | 1__PZvX3_EIiF4OVC7txB63ia_ubl3eyo |
| Final+Assembly/skf_bearing_w_637_4_x-2z_2_3.iam | 261632 | 11F5R2Nm8T7NwKH1KBhVSAW1oDd1OYEma |
| Final+Assembly/skf_bearing_w_637_8-2z_2.iam | 245248 | 1BDJi79_XrMXSED0Sob278fTb83w1Led1 |
| Final+Assembly/skf_bearing_w_637_8-2z_2_01.ipt | 166400 | 1PjK22IGeiBPBwZOv7dTjdPKg6f2arPDp |
| Final+Assembly/skf_bearing_w_637_8-2z_2_02.ipt | 139776 | 1XvklP2XXkwFbSz_Sn3NSKOPgbVLRD8e8 |
| Final+Assembly/skf_bearing_w_637_8-2z_2_03.ipt | 111104 | 1WE6PnLdMlibsqi0bzZ54-AsQ3lPDp_ou |
| Final+Assembly/skf_bearing_w_637_8-2z_2_04.ipt | 116736 | 1rDr9LqHCtLs_rjtoV_jejWsrxAy23gGn |
| Final+Assembly/skf_bearing_w_637_8-2z_2_05.ipt | 183296 | 1Do1SCh4eFsdZZ3QtcDjfG24qt9qiEKof |
| Final+Assembly/skf_bearing_w_637_8-2z_2_1.iam | 245248 | 1eeP7Vcxy_HLvW1cglpnbWhiv6bUvK-I5 |
| Final+Assembly/skf_bearing_w_637_8-2z_2_2.iam | 245248 | 1XMYztZ2Z0dyuiU_ctOVBHOY0vEOhrFR7 |
| Final+Assembly/skf_bearing_w_637_8-2z_2_3.iam | 245248 | 18tB-nH_mSpDYNed--O9Q9RSkyC3gTanM |
| Final+Assembly/skf_bearing_w_637_8-2z_2_4.iam | 245248 | 1FQTRFBm5_c22I3jegQJiUoceyAj-fr_u |
| Final+Assembly/SMTSO-M2_5-4ET.ipt | 543232 | 15RLONkfVZXqYRYww6Av0bm9af-ohjSKb |
| Final+Assembly/SMTSO-M2_5-9ET.ipt | 928256 | 1lqUMNBD9hYuqdcCP8glOFhpdkvEKX1Ay |
| Final+Assembly/SOT23-3-83023.ipt | 93696 | 1DxrQ0eP3xSIC0Fy4Tg2iuwXhKDhz5-Au |
| Final+Assembly/SOT23-3-83464.ipt | 93696 | 1bGD_ZE0XWbeMnuoBacAiG4DYUJzs9an3 |
| Final+Assembly/SOT23-3-83905.ipt | 104960 | 1G-17ZBL7crpVjpXD2jJiOR8lDbKCK1KV |
| Final+Assembly/SOT23-3-84346.ipt | 88064 | 1xnH3aOQ1-VN8qjPMuzYIQjW2qMbNFP_b |
| Final+Assembly/SOT23-5 v1.ipt | 238592 | 1fbcMOZyauxXWALakr3DUYOLssEMs312T |
| Final+Assembly/SOT23-6-85129.ipt | 93696 | 1HKsvCiKB7MHGqPPt_lWfOzloRL_9nlkL |
| Final+Assembly/SOT23-6-85570.ipt | 104960 | 1DDDd62hedIFT4a45d-KQJ-0UACRB32y5 |
| Final+Assembly/SOT23-6-86011.ipt | 104960 | 1vacMfbH-Vdup3eSFySuIX1wgL2doE_IP |
| Final+Assembly/SOT23-6-86452.ipt | 93696 | 1tPGpxlJh44Ph72Q6VlCWg_vHsQNgniOA |
| Final+Assembly/SOT23-6-86893.ipt | 93696 | 1jWM2UgdDveciaWDzWGpKDwUpSziNjQQe |
| Final+Assembly/SOT23-6-87334.ipt | 104960 | 17fxxhJM73OdOH-b_oJa6Jk5s9fIwwSSF |
| Final+Assembly/SOT23-6-87775.ipt | 93696 | 1YZ_UrX7ftSiThVvwynQj-WjjcBkDDl_0 |
| Final+Assembly/SPHERE-48537.ipt | 127488 | 16Eh503n6_z-Q-7KOD05xuipOGKXegn0k |
| Final+Assembly/SPHERE-48783.ipt | 123904 | 1Nn2V5COfpETWXiQn4cgl-voTgV6Jgfd5 |
| Final+Assembly/Sponge v2.ipt | 157696 | 135u1BYD9r2EjAtrKAIoLyDuCpqDf8J2U |
| Final+Assembly/sponge_holder v2.ipt | 229888 | 19W3-nzoE2GFQYqF1lzGk3DWPYuPrG0n_ |
| Final+Assembly/Spring_FL.ipt | 410112 | 1Yw7O-V7AlLYdRwLIDS7XzF7DqBUknIYW |
| Final+Assembly/Spring_FR.ipt | 664064 | 1QrhdJkgDdBkaYSKkvneji5z8OhIbeime |
| Final+Assembly/Spring_RL.ipt | 439296 | 1Pw5-C9V9YEVwNGR-60cCS1Atxut33C5V |
| Final+Assembly/Spring_RR.ipt | 669184 | 1uVL3spUoRXqLrIC1oRHixHTG8E_7KMNs |
| Final+Assembly/SS-12D06L6_RGB8421504_1.ipt | 415744 | 1G95UZZShMP_YniuDJYx0IMZdYv1c_8hp |
| Final+Assembly/SS-12D06L6_RGB8421504_2.ipt | 144384 | 1A-zhJPgX4jKQFHuHseMVX-X2y7uv2oKE |
| Final+Assembly/SS-12D06L6_RGB8421504_3.ipt | 84480 | 16EN74aMn6xKi5GWLeDjQr65FID3d62Iz |
| Final+Assembly/SS-12D06L6_RGB8421504_4.ipt | 84480 | 1RYG_LfspSrhaPbmPn3NWOuH4kUPSGhoI |
| Final+Assembly/SS-12D06L6_RGB8421504_5.ipt | 85504 | 1PtGyTXjwMslDgwqZBoiV_V7DJ9OT8VIi |
| Final+Assembly/SS-12D06L6_RGB8421504_6.ipt | 84480 | 1sLH29ckqL6u3Q0uR2aTTifCmwudhZvdW |
| Final+Assembly/SS-12D06L6_RGB8421504_7.ipt | 84480 | 1sxCW6ZeRP4xxA10C3uEjg51IA_QAZQcc |
| Final+Assembly/SS-12D06L6_RGB8421504_8.ipt | 85504 | 1h8OgtILq8Oi5q_ffMsQnoHcZOAW_yYOu |
| Final+Assembly/SS-12D06L6_RGB8421504_ASM.iam | 146944 | 102BYW_SHRlu1WA4VStXxnWgJKH5AXBzB |
| Final+Assembly/SS54_SMA_ASM.iam | 116736 | 1gdAu_MJ1PWw08Dz8woFVeK3WiwB42n7S |
| Final+Assembly/Stm32 supports v1.ipt | 87552 | 1vHiM-xCAwhxzXgYCIT_q9nfvQZxBIHoZ |
| Final+Assembly/STM32F401RET6U.ipt | 690176 | 1UE188V43xXT0d6NvX6JQX-k9Gk-ax8_j |
| Final+Assembly/STM32lqfp64.ipt | 659968 | 1UWWzdwH3Pt_3X1TUDaBWEeNIdCXARGgw |
| Final+Assembly/Suspension Front and Rear v3.iam | 4829184 | 1v_uNM6BdvwhpWTFmgjvoILDLd9jn8WYW |
| Final+Assembly/T2.ipt | 222720 | 1St6GqGuFa8AyJTgL-bi4zp_hMpQHd7tP |
| Final+Assembly/TERMINAIS.ipt | 97792 | 1cDG5vdslHazc2P3nQQgBQDJQZrm3Kmpd |
| Final+Assembly/transmission v1.ipt | 92160 | 1vbhys1vomVaRgdno9h0mlPp_E_oLp2gv |
| Final+Assembly/U10_ASM.iam | 109056 | 1Ctk42PfwJY3Dw7001u7ltcywPSftM_Wj |
| Final+Assembly/U11_ASM.iam | 214528 | 1qc_z30Asc13DBxbwSGD7J5fMgueLWtOg |
| Final+Assembly/U1_ASM.iam | 89600 | 1czb4tYB3AhrUfKnZgSi1po9rL75OCNZs |
| Final+Assembly/U2_ASM.iam | 89600 | 1_w5Vp82OrYcjDKa7nHK8eWkrG6YfSbRK |
| Final+Assembly/U3_ASM.iam | 89600 | 1liJI6uZdEG3-LCHIJGnmLbQq8mDE6zjl |
| Final+Assembly/U4_ASM.iam | 89600 | 1dv4ZnHMScVnDZGvpi05R0ihnk2Whr64d |
| Final+Assembly/U5_ASM.iam | 89600 | 1tnEYpUf0HdgNu6UvKJjgrgWJhptN65PH |
| Final+Assembly/U6_ASM.iam | 89600 | 1RxbpAFCsHXNzeuYR48iX71iAQkyUk3KP |
| Final+Assembly/U7_ASM.iam | 109056 | 1pvJQ_rB1Y0ScdbYbWx0NMa9pMYOkMYPT |
| Final+Assembly/U8_ASM.iam | 214528 | 1uniPk4lH9Y-L-xv7cJUm3V1_RaAxGYXA |
| Final+Assembly/U9_ASM.iam | 109056 | 1FgQ2fvuUe30wFdEPiMf9QnbfzZX-CGrJ |
| Final+Assembly/UPS-Power-Module-C v2.iam | 1396736 | 1KOQDMS8GUec_biU6xMylr4MySUPowns8 |
| Final+Assembly/UPS_POWER_MODULE_C__ASM.iam | 824320 | 1Icm4c5-dzwfRX_LlhTK2KBYaRHV7EKUP |
| Final+Assembly/USER_LIBRARY-1812.ipt | 269312 | 14AJ56H4qsBHrNiGCZNyiG15PaAkgx8si |
| Final+Assembly/USER_LIBRARY-SOP-8.ipt | 171008 | 16KNxyRdRUu-_bq3tW-n_hShrbpCIdVH1 |
| Final+Assembly/varsi_1.ipt | 196608 | 1WTYVANuw17dhcdI1oobcsvUlc_O8BYeZ |
| Final+Assembly/varsi_2.ipt | 197120 | 196UeW2DgFIUasgs4dwu80_rllA-ljMtV |
| Final+Assembly/varsi_3.ipt | 197120 | 1ClgzIC_uPYBH7ccEPwRwZR1X8xxm7Kct |
| Final+Assembly/varsi_4.ipt | 197120 | 1p7RQFxbZXkWzNeSc34t5AnMA4xrn0lXI |
| Final+Assembly/varsi_mutteri_1.ipt | 509952 | 1Y-GSh5X7crsqEzVKDg_S1Bkbv-1X4IH8 |
| Final+Assembly/varsi_mutteri_2.ipt | 509952 | 1E5D1o-RxBbJti1lSwHSAhdVqxTw4wsw5 |
| Final+Assembly/varsi_mutteri_3.ipt | 509952 | 1NbfcthJw9YIq4Wegb-_HkHl6ZhflV9M3 |
| Final+Assembly/varsi_mutteri_4.ipt | 509952 | 1lpSidemtXNEQsml2RPKtwRwm6gkeh2yK |
| Final+Assembly/VSB_071C125D.ipt | 84480 | 1WOc3ZezClc5CCOrAj1zJ-5knV_7JHK1T |
| Final+Assembly/VST_071C125D.ipt | 87040 | 1uhEYx_j905sRUOmAK1p0_u_g3AW6QPhU |
| Final+Assembly/VTB_045CT071CB125D020P.ipt | 87040 | 1ixJ7fEnW7TiEwxYSXJ8uDL0_qTgSX378 |
| Final+Assembly/WIFI_ANTENNA_P3526.ipt | 99840 | 1rOfCkGocEDjcVYgBekTDjfYC3IcQ3OOH |
| Final+Assembly/WIRE_FAN_P3518.ipt | 696320 | 1Kf-TULnZpGgnRGpiY913Z90ZgCFoMDm- |
| Final+Assembly/WLP6_050_156X106_1.ipt | 81408 | 1jLZAG9wMrZtG-dGFs_CXR39lLKC29fce |
| Final+Assembly/X1^NUCLEO-F401RE.ipt | 128512 | 1rjBJrhL5hIJUNdqUwy0hByvnxxK1LCGD |
| Final+Assembly/X2.ipt | 382464 | 1Rtt3Dse9oN0CbVKCaDHq6A-keMRh--sR |
| Final+Assembly/XB-DC-005C-2A-1_3.ipt | 535552 | 1I_5aFJqM6CGbvhwFNRMLRZr7a-i9kqLr |
| Final+Assembly/XTAL-20X16_1.ipt | 80896 | 1Jc45XaUH95RFFbPoE_emPSfapxeJsiXA |
| Final+Assembly/YC164_RESPACK v1.ipt | 260096 | 1HoGo3699kIpqiReTIaBqrmSXZ9J9oIOd |
| Final+Assembly/ylä_lenkki_1.ipt | 113664 | 1uD8pz7ylTSQ09Ho5SCIutjOBT3v4l2Sr |
| Final+Assembly/ylä_lenkki_2.ipt | 113664 | 1GP17RE2gGmYk5lFoA06KyYwaBCn8Ohqz |
| Final+Assembly/ylä_lenkki_3.ipt | 113664 | 1uaHL9poteg2cHyR-nHU7S1y4IS3QC8Hx |
| Final+Assembly/ylä_lenkki_4.ipt | 113664 | 1QqKHlsLQFVP0AsXzYA9OpANh6u5sAIbb |

## 2. Inventor/CAD part names grouped by likely function (grouping is INFERRED from file names)

### Chassis / main structure (team-designed) - 17 files
1_ASM.iam; b1.ipt; b2.ipt; Chassis v2.ipt; Clip for Cars.ipt; com_but.ipt; com_top.iam; Component8.ipt; Connecting plate read and Front v7.ipt; Connector between rear end gear cover and chassis v1.ipt; CYLINDER.ipt; Final Assembly.iam; Final Mount v5.ipt; Gear cover Rear end v2.ipt; OPEN_CASCADE_STEP_TRANSLATOR_6_.ipt; Part160.ipt; Part700.ipt

### Suspension: springs / shocks / links (Finnish-named parts: ylä_lenkki=upper link, ala_holkki=lower bushing, ala_mutteri=lower nut, varsi=rod/arm, varsi_mutteri=rod nut, runko=body/housing) - 32 files
ala_holkki_1.ipt; ala_holkki_2.ipt; ala_holkki_3.ipt; ala_holkki_4.ipt; ala_mutteri_1.ipt; ala_mutteri_2.ipt; ala_mutteri_3.ipt; ala_mutteri_4.ipt; Rear suspension pole connector v2.ipt; runko_1.ipt; runko_2.ipt; runko_3.ipt; runko_4.ipt; SPHERE-48537.ipt; SPHERE-48783.ipt; Spring_FL.ipt; Spring_FR.ipt; Spring_RL.ipt; Spring_RR.ipt; Suspension Front and Rear v3.iam; varsi_1.ipt; varsi_2.ipt; varsi_3.ipt; varsi_4.ipt; varsi_mutteri_1.ipt; varsi_mutteri_2.ipt; varsi_mutteri_3.ipt; varsi_mutteri_4.ipt; ylä_lenkki_1.ipt; ylä_lenkki_2.ipt; ylä_lenkki_3.ipt; ylä_lenkki_4.ipt

### Steering (Ohjaus = steering in Finnish) and servo - 7 files
Ohjaus.iam; Servo Connector .ipt; Servo Connector 2 v1.ipt; Servo connector part 1.ipt; Servo Motor v2.iam; Servo.iam; servo_fixing v2.ipt

### Drivetrain (motor, driveshaft, transmission, gears) - 5 files
BLDC motor v2.ipt; Driveshaft.iam; Gear.ipt; qwicc v1.ipt; transmission v1.ipt

### Chassis-kit numbered parts MV28xxx (likely 1/10 chassis kit parts, wheel/hub/knuckle assemblies FL/FR/RL/RR) INFERRED - 32 files
MV28002_FL.iam; MV28002_FR.iam; MV28002_RL.iam; MV28002_RR.iam; MV28003.ipt; MV28004.ipt; MV28005.ipt; MV28006.ipt; MV28007.ipt; MV28008.ipt; MV28013.ipt; MV28015.ipt; MV28016.iam; MV28016_1 (1).iam; MV28016_1.ipt; MV28016_2.ipt; MV28016_3.ipt; MV28016_4.ipt; MV28016_5.ipt; MV28017.ipt; MV28017_C.ipt; MV28018.ipt; MV28019_A.ipt; MV28019_B.ipt; MV28019_C.ipt; MV28019_D.ipt; MV28022.ipt; MV28023.ipt; MV28024.ipt; MV28026.ipt; MV28055.ipt; MV28055_B.ipt

### Bearings (SKF W 627/6-2Z, W 637/8-2Z, W 637/4 X-2Z; .iam = bearing instance, _0x.ipt = bearing sub-bodies) - 30 files
skf_bearing_w_627_6-2z_2.iam; skf_bearing_w_627_6-2z_2_01.ipt; skf_bearing_w_627_6-2z_2_02.ipt; skf_bearing_w_627_6-2z_2_03.ipt; skf_bearing_w_627_6-2z_2_04.ipt; skf_bearing_w_627_6-2z_2_05.ipt; skf_bearing_w_627_6-2z_2_1.iam; skf_bearing_w_627_6-2z_2_2.iam; skf_bearing_w_627_6-2z_2_3.iam; skf_bearing_w_627_6-2z_2_4.iam; skf_bearing_w_627_6-2z_2_5.iam; skf_bearing_w_637_4_x-2z_2.iam; skf_bearing_w_637_4_x-2z_2_01.ipt; skf_bearing_w_637_4_x-2z_2_02.ipt; skf_bearing_w_637_4_x-2z_2_03.ipt; skf_bearing_w_637_4_x-2z_2_04.ipt; skf_bearing_w_637_4_x-2z_2_05.ipt; skf_bearing_w_637_4_x-2z_2_1.iam; skf_bearing_w_637_4_x-2z_2_2.iam; skf_bearing_w_637_4_x-2z_2_3.iam; skf_bearing_w_637_8-2z_2.iam; skf_bearing_w_637_8-2z_2_01.ipt; skf_bearing_w_637_8-2z_2_02.ipt; skf_bearing_w_637_8-2z_2_03.ipt; skf_bearing_w_637_8-2z_2_04.ipt; skf_bearing_w_637_8-2z_2_05.ipt; skf_bearing_w_637_8-2z_2_1.iam; skf_bearing_w_637_8-2z_2_2.iam; skf_bearing_w_637_8-2z_2_3.iam; skf_bearing_w_637_8-2z_2_4.iam

### Fasteners / spacers / standoffs - 14 files
AS 1285 - M3(2).ipt; bolts.ipt; ISO 7045 - M1,6 x 6_ - 4.8 - Z - ISO.ipt; ISO 7046-1 - M2 x 5_ - 4.8 - H - ISO.ipt; M1_6_0_35PITX4MM_MACHINE.ipt; M2 6mm Spacers v1.ipt; M2 8mm bolt v2.ipt; M3 10mm bolt v1.ipt; M3 10mm spacer v2.ipt; m3 bolt v1.ipt; Screw_ISO_10642_M3x12_A2 v1.ipt; Screw_ISO_10642_M3x18_A2 v1.ipt; SMTSO-M2_5-4ET.ipt; SMTSO-M2_5-9ET.ipt

### Electronics mounts / holders (team-designed) - 15 files
battery case.ipt; battery terminal +.ipt; battery terminal -.ipt; battery washer.ipt; battery_holder v2.ipt; battery_limiter v3.ipt; case_holder_back_Original v1.ipt; case_holder_front v5.ipt; IMU support Version1 v16.ipt; PDB support v4.ipt; Power Distribution Board Component v3.ipt; Power Distribution Board Support v6.ipt; Sponge v2.ipt; sponge_holder v2.ipt; Stm32 supports v1.ipt

### Battery models - 8 files
18650 battery v2.iam; 18650 battery v2_1.iam; 18650 battery v2_2.iam; BAT1_ASM.iam; Battery (7.4V 5200Mah 35C 2S) v3.ipt; HOLD_21700-3P-68719_ASM.iam; HOLD_21700-3P-70059.ipt; HOLD_21700_CON.ipt

### Sensors (IMU, depth camera) - 4 files
BNO055-9axis-IMU v2.ipt; BNO085-9axis-IMU v1.ipt; IMU BNO085 v1.iam; IntelRealsense_D435_Multibody v3.ipt

### STM32 Nucleo-F401RE board model + generic SMD component bodies (pins, SOT23, TSSOP, passives; some may belong to other PCB models) INFERRED - 110 files
0402_H040.ipt; 0402_H060.ipt; 0603_H060.ipt; 0603_H100.ipt; 0805_H140.ipt; 0805_H150.ipt; 0805_H160.ipt; 1206_H180.ipt; additional^NUCLEO-F401RE.ipt; BODY-TSSOP.ipt; BSS138PS v2.ipt; C0201_1.ipt; C0402_1XX.ipt; CAPC-0603-T0.9-BN v1.ipt; CAPC-0805-T0.95-BN v1.ipt; CD74HC4050PW v2.iam; CERAMICBODY-10092.ipt; CERAMICBODY-137895.ipt; CERAMICBODY-14581.ipt; CERAMICBODY-22731.ipt; CERAMICBODY-89294.ipt; CERAMICBODY-99373.ipt; cn1.ipt; cn10.ipt; cn4.ipt; cn6.ipt; cn7.ipt; cn8.ipt; cn9.ipt; COATINGBODY-10261.ipt; COATINGBODY-22900.ipt; COATINGBODY-89463.ipt; Crystal_XTAL3215_32.768KHz v2.ipt; DFN2X2-8_1.ipt; ENCAPSULAMENTO.ipt; EXTRUDED-133758.ipt; EXTRUDED-133955.ipt; EXTRUDED-139388.ipt; EXTRUDED-139585.ipt; EXTRUDED-139777.ipt; EXTRUDED-48068.ipt; EXTRUDED-48260.ipt; EXTRUDED-48591.ipt; EXTRUDED-99736.ipt; EXTRUDED-99933.ipt; FID_40_80SM.ipt; jp1 kon.ipt; jp1.ipt; jp2_2 pin.ipt; jp2_3 pin .ipt; Jumper 1.ipt; KEY-6X6X8-0001.ipt; L3.ipt; L_2016_1.ipt; L_MAMK2520_1.ipt; LEAD-TSSOP.ipt; LED 0603 single color v1.ipt; MB1136 rev C.ipt; NUCLEO-F401RE v5.iam; PIN-1.ipt; PIN-2.ipt; PIN1-10484.ipt; PIN1-134224.ipt; PIN1-95074.ipt; PIN1BODY-21692.ipt; PIN1BODY-88276.ipt; PIN1BODY-9074.ipt; PIN2-12498.ipt; PIN2-136062.ipt; PIN2-97213.ipt; PIN2BODY-22195.ipt; PIN2BODY-88785.ipt; PIN2BODY-9583.ipt; PSM1040_SERIES_SMD_MOLDING_INDU.ipt; QFN6_2X2MM_1.ipt; R0201_1.ipt; R0402_1XX.ipt; SOT23-3-83023.ipt; SOT23-3-83464.ipt; SOT23-3-83905.ipt; SOT23-3-84346.ipt; SOT23-5 v1.ipt; SOT23-6-85129.ipt; SOT23-6-85570.ipt; SOT23-6-86011.ipt; SOT23-6-86452.ipt; SOT23-6-86893.ipt; SOT23-6-87334.ipt; SOT23-6-87775.ipt; SS-12D06L6_RGB8421504_1.ipt; SS-12D06L6_RGB8421504_2.ipt; SS-12D06L6_RGB8421504_3.ipt; SS-12D06L6_RGB8421504_4.ipt; SS-12D06L6_RGB8421504_5.ipt; SS-12D06L6_RGB8421504_6.ipt; SS-12D06L6_RGB8421504_7.ipt; SS-12D06L6_RGB8421504_8.ipt; SS-12D06L6_RGB8421504_ASM.iam; SS54_SMA_ASM.iam; STM32F401RET6U.ipt; STM32lqfp64.ipt; T2.ipt; TERMINAIS.ipt; USER_LIBRARY-1812.ipt; USER_LIBRARY-SOP-8.ipt; X1^NUCLEO-F401RE.ipt; X2.ipt; XB-DC-005C-2A-1_3.ipt; XTAL-20X16_1.ipt; YC164_RESPACK v1.ipt

### Waveshare UPS Power Module C model + PCB reference-designator sub-assemblies (R*_ASM, C*_ASM, U*_ASM...; could belong to UPS board and/or Power Distribution Board model) INFERRED - 129 files
BOARD_ASM.iam; C10_ASM.iam; C11_ASM.iam; C12_ASM.iam; C13_ASM.iam; C14_ASM.iam; C15_ASM.iam; C16_ASM.iam; C17_ASM.iam; C18_ASM.iam; C19_ASM.iam; C1_ASM.iam; C20_ASM.iam; C21_ASM.iam; C2_ASM.iam; C3_ASM.iam; C4_ASM.iam; C5_ASM.iam; C6_ASM.iam; C7_ASM.iam; C8_ASM.iam; C9_ASM.iam; CERAMIC_CAPACITOR_0603_H32MIL_ASM.iam; CERAMIC_CAPACITOR_0805_H50MIL_ASM.iam; CERAMIC_CAPACITOR_1206_H63MIL_ASM.iam; CN3704-1_1.ipt; CN3704-1_10.ipt; CN3704-1_11.ipt; CN3704-1_12.ipt; CN3704-1_13.ipt; CN3704-1_14.ipt; CN3704-1_15.ipt; CN3704-1_16.ipt; CN3704-1_17.ipt; CN3704-1_18.ipt; CN3704-1_19.ipt; CN3704-1_2.ipt; CN3704-1_20.ipt; CN3704-1_3.ipt; CN3704-1_4.ipt; CN3704-1_5.ipt; CN3704-1_6.ipt; CN3704-1_7.ipt; CN3704-1_8.ipt; CN3704-1_9.ipt; CN3704-1_ASM.iam; D1_ASM.iam; D2_ASM.iam; D3_ASM.iam; D4_ASM.iam; D5_ASM.iam; D6_ASM.iam; INA1_ASM.iam; J1_ASM.iam; J2_ASM.iam; L1_ASM.iam; L2_ASM.iam; L3_ASM.iam; LED1_ASM.iam; LED2_ASM.iam; LED3_ASM.iam; M1_ASM.iam; M2_ASM.iam; M3_ASM.iam; M4_ASM.iam; M5_ASM.iam; PCB_ASM.iam; Printed Circuit Board.ipt; Q1_ASM.iam; Q2_ASM.iam; Q3_ASM.iam; Q4_ASM.iam; Q5_ASM.iam; Q6_ASM.iam; Q7_ASM.iam; R10_ASM.iam; R11_ASM.iam; R12_ASM.iam; R13_ASM.iam; R14_ASM.iam; R15_ASM.iam; R16_ASM.iam; R17_ASM.iam; R18_ASM.iam; R19_ASM.iam; R1_ASM.iam; R20_ASM.iam; R21_ASM.iam; R22_ASM.iam; R23_ASM.iam; R24_ASM.iam; R25_ASM.iam; R26_ASM.iam; R27_ASM.iam; R28_ASM.iam; R29_ASM.iam; R2_ASM.iam; R30_ASM.iam; R31_ASM.iam; R32_ASM.iam; R33_ASM.iam; R34_ASM.iam; R35_ASM.iam; R36_ASM.iam; R37_ASM.iam; R3_ASM.iam; R4_ASM.iam; R5_ASM.iam; R6_ASM.iam; R7_ASM.iam; R8_ASM.iam; R9_ASM.iam; RESISTOR_0603_ASM.iam; RESISTOR_0805_ASM.iam; RESISTOR_2512_ASM.iam; S1_ASM.iam; U10_ASM.iam; U11_ASM.iam; U1_ASM.iam; U2_ASM.iam; U3_ASM.iam; U4_ASM.iam; U5_ASM.iam; U6_ASM.iam; U7_ASM.iam; U8_ASM.iam; U9_ASM.iam; UPS-Power-Module-C v2.iam; UPS_POWER_MODULE_C__ASM.iam

### NVIDIA Jetson Orin Nano dev kit model (P3766 carrier / P3767 module / P3768 kit, NVIDIA PN-style names, fan, WiFi, NVMe) - 123 files
032-0681-000_1.ipt; 032-0696-000_1.ipt; 032-0796-000_1.ipt; 064-0267-000_1.ipt; 064-0404-000_1.ipt; 064-0437-000_1.ipt; 065-0738-000_1.ipt; 074-0221-000_3.ipt; 074-0239-000_1.ipt; 080-1243-000_3.ipt; 080-1263-000_1_OBSOLETE.ipt; 080-1263-000_2.ipt; 080-1483-000_2.ipt; 080-1655-000_3.ipt; 080-1656-000_3.ipt; 080-1890-000_1.ipt; 080-1898-000_1.ipt; 080-2191-000_1.ipt; 085-0347-000_1.ipt; 086-0311-000_1.ipt; 090-0155-000_1.ipt; 090-0172-000_1.ipt; 090-0243-000_1.ipt; 090-0296-000_2.ipt; 090-0343-000_1.ipt; 090-0377-000_1.ipt; 090-0378-000_1.ipt; 091-0022-000_1.ipt; 092-0073-000_1.ipt; 095-0180-000-TS1.ipt; 095-0180-000-TS1_ASM.iam; 10372664752_ASM.iam; 10890764320_ASM.iam; 10890767520_ASM.iam; 10890767920_ASM.iam; 115-0085-000_1.ipt; 115-0138-000_1.ipt; 115-0655-000_3.ipt; 115-1921-000_3.ipt; 115-2177-000_2.ipt; 115-2544-000_1.ipt; 115-2747-000_1.ipt; 115-2766-000_1.ipt; 115-2791-000_1.ipt; 115-2838-000_1.ipt; 115-3110-000_1.ipt; 130-1221-000_1.ipt; 130-1404-000_1.ipt; 142-13526-1000-A01-SKU0000.ipt; 142-13526-1000-A01-SKU0000_ASM.iam; 155-0576-000.ipt; 155-0697-000_2_AF0.ipt; 155-0697-000_2_AF1.ipt; 155-0697-000_2_AF2.ipt; 155-0899-000.ipt; 155-0900-000.ipt; 155-0901-000.ipt; 155-GROGU-000.ipt; 174-0159-000_2.ipt; 195-3883-000_1.ipt; 300-0518-000_1.ipt; 300-0859-000_1.ipt; 300-0868-000_3.ipt; 300-0906-000_1.ipt; 300-1070-000_3.ipt; 300-1133-000_1.ipt; 300-1185-000_1.ipt; 300-1253-000_1.ipt; 300-1278-000_1.ipt; 315-0992-000_1.ipt; 315-1022-000_1.ipt; 316-0538-000_1.ipt; 316-0703-000_1.ipt; 320-1004-000_2.ipt; 330-0266-000_M2_WIFI_MODULE_ASM.iam; 330-0266-000_MODULE_BOARD.ipt; 3514-IMPELLER-J441-346-2_6.ipt; 3514_18.ipt; 3514_ASM_1112_ASM.iam; 3514_ASM_2_ASM.iam; 375-0137-000.ipt; 5960846608_ASM.iam; 5960846848_ASM.iam; 5960853488_ASM.iam; 5960853968_ASM.iam; 600-13768-0000-A04.ipt; 600-13768-0000-A04_ASM.iam; 6262047504_ASM.iam; 6262047984_ASM.iam; 6262057024_ASM.iam; 6262057264_ASM.iam; 6262057584_ASM.iam; BGA234_055_750X1050_1.ipt; COAXIAL_CABLE_WIFI_LEFT_P3526.ipt; COAXIAL_CABLE_WIFI_P3526.ipt; GROGU_MODULE_BOARD_ME.ipt; LEAFSPRING-P3767-CG.ipt; LL_VENDOR_DATECODE_TOP_SML.ipt; LOGO_LABEL_699_PPID_0050X0050.ipt; LOGO_LABEL_PPID_0180X0050.ipt; LOGO_SILK_180_I560.ipt; LOGO_SILK_HF_I0185X0120.ipt; LTPT025C.ipt; LTPT071C125D.ipt; LTPT089C125D.ipt; MECH_RECT_01000X00790_HOLES_C_AF0.ipt; MULTI_QFN020R_P050_0025X00_GREY.ipt; NAND_BGA272_1.ipt; NVME-M-2_ASM.iam; P3526_WIFI_ANT_LEFT_ASM.iam; P3526_WIFI_ANT_MODULE_ASM.iam; P3766-P3768SKU4-P3767ENVELOPE v5.iam; P3767-GROGU_ASM.iam; P3767_ASM.iam; P4M8A_VA_20220418C_1.ipt; P4M8A_VA_20220418C_ASM_1_ASM.iam; QFN020Q_P050_0030_T018X018.ipt; VSB_071C125D.ipt; VST_071C125D.ipt; VTB_045CT071CB125D020P.ipt; WIFI_ANTENNA_P3526.ipt; WIRE_FAN_P3518.ipt; WLP6_050_156X106_1.ipt

### 2b. Interpretation of the CAD part list (INFERRED from names)
- Top-level assembly: `Final Assembly.iam` (15,650,816 bytes, id 1xrk5prVKWkkt3Px0ReYfaXcWM575JXLE) - the whole car; also exported as car_1/Final+Assembly.dwg/.stl/.f3z (not opened).
- Team-designed structural/mount parts (names in plain English with "vN" version suffixes, i.e. iterated designs): Chassis v2, Final Mount v5, Connecting plate read[rear] and Front v7, Connector between rear end gear cover and chassis v1, Gear cover Rear end v2, Rear suspension pole connector v2, Suspension Front and Rear v3 (.iam), IMU support Version1 v16 (16 iterations), Stm32 supports v1, PDB support v4, Power Distribution Board Support v6, Power Distribution Board Component v3, case_holder_front v5, case_holder_back_Original v1, battery_holder v2, battery_limiter v3, battery case, battery terminal +/-, battery washer, Sponge v2 + sponge_holder v2 (INFERRED: foam pad, e.g. under battery/electronics or bumper), Clip for Cars, servo_fixing v2, Servo Connector / Servo Connector 2 v1 / Servo connector part 1, transmission v1, qwicc v1 (unknown; INFERRED possibly QuicRun motor mount/adapter).
- Suspension: 4 springs (Spring_FL/FR/RL/RR); Finnish-named shock/link parts x4 each: ylä_lenkki_1-4 (upper link), ala_holkki_1-4 (lower bushing), ala_mutteri_1-4 (lower nut), varsi_1-4 (rod), varsi_mutteri_1-4 (rod nut), runko_1-4 (body) -> INFERRED 4 coil-over shock absorbers; SPHERE-x2 (ball joints, INFERRED).
- Steering: Ohjaus.iam ("steering" in Finnish), Servo.iam, Servo Motor v2.iam, servo_fixing v2.
- Drivetrain: BLDC motor v2 (INFERRED QuicRun Fusion SE 36x58 mm motor/ESC), Driveshaft.iam, transmission v1, Gear.ipt, Gear cover Rear end v2.
- Chassis-kit parts MV28002_FL/FR/RL/RR (4 corner assemblies), MV28003-MV28008, MV28013, MV28015, MV28016 (+_1.._5), MV28017(+_C), MV28018, MV28019_A-D, MV28022-24, MV28026, MV28055(+_B). INFERRED: manufacturer part numbers of the RC chassis kit (wheel/hub/knuckle/arm parts); no document in the folder names the chassis.
- Bearings (SKF stainless "W" series deep-groove, -2Z shielded): W 627/6-2Z x6 instances (.iam), W 637/8-2Z x5 instances, W 637/4 X-2Z x4 instances -> 15 bearing instances total (counting .iam files; each also has _01.._05 .ipt sub-bodies). INFERRED: wheel-hub and drivetrain bearings.
- Fasteners: AS 1285 - M3(2), ISO 7045 M1.6x6, ISO 7046-1 M2x5, M2 6mm Spacers v1, M2 8mm bolt v2, M3 10mm bolt v1, M3 10mm spacer v2, m3 bolt v1, Screw ISO 10642 M3x12 and M3x18 (A2 countersunk), SMTSO-M2.5-4ET and -9ET (SMD standoffs), bolts.ipt, M1.6 machine screw.
- Electronics represented in CAD: NVIDIA Jetson Orin Nano dev kit (P3766 carrier, P3767 module "GROGU", P3768 SKU4 envelope; fan 3514 impeller + WIRE_FAN_P3518; P3526 Wi-Fi antennas; M.2 Wi-Fi module 330-0266; NVMe M.2), Waveshare "UPS-Power-Module-C v2" / UPS_POWER_MODULE_C (with 18650 battery v2 x3 and HOLD_21700-3P cell holder, CN3704 charger IC model with 20 sub-bodies, INA1 current-sensor INFERRED INA219), STM32 NUCLEO-F401RE v5 (MB1136 rev C, STM32F401RET6U, LQFP64), BNO055-9axis-IMU v2, BNO085-9axis-IMU v1 + IMU BNO085 v1.iam, IntelRealsense_D435_Multibody v3 (D435 depth camera model), "Battery (7.4V 5200Mah 35C 2S) v3" (2S 5200 mAh 35C LiPo model), Power Distribution Board Component v3 (the BFMC powerboard, INFERRED).
- So the CAD indicates the as-designed Car1 stack: chassis + 4-wheel suspension, servo steering, BLDC (QuicRun) drive, Jetson Orin Nano (with UPS module C on 18650 cells), STM32 Nucleo, BNO055 and BNO085 IMUs on an IMU support, RealSense D435, 2S 5200 mAh LiPo, BFMC power distribution board. (INFERRED)

## 3. Datasheets / documents - key specs

### 3.1 NVIDIA Jetson Orin Nano Super Developer Kit datasheet (jetson-orin-datasheet-nano-developer-kit-3575392-r2-1.pdf, DEC24, 2 pages, read fully)
- "up to 67 TOPS of AI performance - a 1.7X improvement over its predecessor"; price "$249".
- Kit content (P3766): Jetson Orin Nano 8GB module with heat sink + reference carrier board, DC power supply, 802.11ac/abgn wireless NIC, Quick Start Guide.
- Module: GPU NVIDIA Ampere, 1024 CUDA cores, 32 tensor cores; CPU 6-core Arm Cortex-A78AE v8.2 64-bit, 1.5MB L2 + 4MB L3; Memory 8GB 128-bit LPDDR5, 102 GB/s; Storage SD card slot + external NVMe; Video encode 1080p30 by 1-2 CPU cores; decode 1x4K60 / 2x4K30 / 5x1080p60 / 11x1080p30 (H.265); Power 7 W-25 W.
- Carrier: 2x MIPI CSI-2 22-pin camera connectors; M.2 Key M x4 PCIe Gen3; M.2 Key M x2 PCIe Gen3; M.2 Key E; 4x USB 3.2 Gen2 Type-A; USB-C (UFP); 1x GbE; 1x DP 1.2 (+MST); 40-pin header (UART, SPI, I2S, I2C, GPIO); 12-pin button header; 4-pin fan header; DC jack.
- Mechanical: 103 mm x 90.5 mm x 34.77 mm (height includes feet, carrier, module, thermal solution).

### 3.2 Jetson Orin Nano Developer Kit Carrier Board Specification SP-11324-001 v1.3 (Dec 2024, ~35 pages, read fully)
- "The Developer Kit Weighs 0.175kg".
- Carrier board 100.00 x 79.00 mm (+/-0.13), 1.57 mm PCB; dev kit 103.00 x 90.50 x 34.77 mm.
- DC jack J16: 9-20 V input ("19V supply provided"); barrel 5.5 mm OD / 2.5 mm pin / 9.5 mm length, centre positive, "Max current supported is 3.5 A". PoE backpower header J18: 9-20 V, 3 A max. PoE option needs 38-60 V -> 5-20 V converter.
- Carrier modified for 5 V-only module supply (VDD_IN = 5 V); "Orin NX 40W (MAXN_SUPER) is NOT supported on the developer kit carrier board".
- Table 5-2 supply capabilities: DCJ_IN 19.0 V 4.2 A; VDD_5V_SYS 5.0 V 7.8 A; VDD_3V3_SYS 3.3 V 5.4 A; 3V3_AO 0.2 A. Main 5 V pre-regulator GS9230.
- Table 5-3 per connector: SO-DIMM (VDD_IN) 5 V 5.0 A; 40-pin header 5 V 0.5 A and 3.3 V 0.1 A; fan 0.15 A; DP 0.5 A; USB-C 0.5 A; USB-A (x4) 0.5 A; M.2 Key E 0.8 A; M.2 Key M (x2) 2.1 A; cameras (x2) 0.26 A. USB-A VBUS load switch per stack limited to 3 A.
- 40-pin header signals are 3.3 V level; optional CAN header J17 (CAN_TX/RX 3.3 V, 2.54 mm); fan header J13 4-pin 1.25 mm, 5 V PWM + tach.

### 3.3 STM32F401xD/xE datasheet (stm32f401re -1.pdf, DS10086 Rev 4, January 2025, 138 pages; only first 80 pages obtained)
- Arm Cortex-M4 + FPU up to 84 MHz, 105 DMIPS; up to 512 KB flash, 96 KB SRAM; 1.7-3.6 V supply; 1x 12-bit 2.4 MSPS ADC up to 16 ch; 16-stream DMA; up to 11 timers (six 16-bit, two 32-bit up to 84 MHz, with PWM/encoder input); up to 81 I/O, all 5 V-tolerant; up to 3x I2C, 3x USART (2x10.5 Mbit/s, 1x5.25 Mbit/s), 4x SPI (up to 42 Mbit/s), SDIO, USB 2.0 FS OTG; Run 146 uA/MHz; Standby 2.4 uA. STM32F401RE = LQFP64 (10x10 mm).

### 3.4 Nucleo-F401RE images (STM32-Nucleo-F401RE(1).png, ...-Pinout(1).png; OCR)
- Board image labels: CN1 ST-LINK USB mini-B, CN2 ST-LINK/Nucleo selector, CN4 SWD, JP6 IDD measurement, B1 USER, B2 RESET, LD1-LD3, CN5/6/8/9 Arduino connectors, CN7/CN10 ST morpho, 32 kHz crystal, board MB1136 rev C.
- Pinout: Arduino D0=PA3 (RX), D1=PA2 (TX), D2=PA10, D3=PB3, D4=PB5, D5=PB4, D6=PB10, D7=PA8, D8=PA9, D9=PC7, D10=PB6, D11=PA7, D12=PA6, D13=PA5, D14=PB9, D15=PB8; A0=PA0, A1=PA1, A2=PA4, A3=PB0, A4=PC1, A5=PC0; morpho headers expose E5V, U5V, VIN, +3V3, +5V, IOREF, VBAT etc.

### 3.5 BNO055 datasheet ("IMU Datasheet-2.pdf", BST-BNO055-DS000-12 Rev 1.2, Nov 2014; ~106 pages, only first 80 pages obtained)
- 9-axis SiP: 14-bit triaxial accelerometer, 16-bit triaxial gyroscope (+/-2000 deg/s), geomagnetic sensor, 32-bit Cortex-M0+ running Bosch sensor fusion.
- Outputs: quaternion, Euler angles, rotation vector, linear acceleration, gravity, heading.
- LGA-28, 3.8 x 5.2 x 1.1 mm; VDD 2.4-3.6 V; VDDIO 1.7-3.6 V; interfaces I2C, UART, HID-I2C; -40...+85 C.
- Accel ranges +/-2/4/8/16 g; gyro +/-125 to +/-2000 deg/s; mag +/-1300 uT (x,y), +/-2500 uT (z), ~0.3 uT resolution.
- Current: 12.3 mA normal (9DOF @100 Hz), 0.4 mA low-power, 0.04 mA suspend. Start-up 400 ms; POR to normal 650 ms.
- Fusion output data rates: IMU/NDOF modes 100 Hz (mag 20 Hz in NDOF); COMPASS 20 Hz; M4G 50 Hz. Heading accuracy figure "+/-2.5 deg" appears in the magnetometer/fusion table. (I2C address table is on p.90, beyond the 80-page limit.)

### 3.6 Hobbywing QuicRun Fusion SE (manual HW-SMC319DUL 20220722 + leaflet; both read fully)
- Integrated FOC brushless motor + ESC for 1/10 crawler; IP67; sensorless FOC/sine-wave drive.
- Continuous current 40 A; LiPo 2-3S (NiMH 6-9 cells); BEC 6 V / 7.4 V selectable, 4 A continuous (switch mode).
- Size/weight: 36 mm dia x 58.1 mm length, 201 g incl. wires and connectors; motor KV 1800KV & 1200KV versions; shaft 3.175 mm, exposed 16.5 mm; 4 poles; mounting 6-M3 on 25.4 mm (drawing), 60 deg.
- Defaults: RPM/Throttle matching Enabled; LiPo cells Auto; Cutoff Disabled (Low/Med/High = 3.0/3.2/3.4 V per cell); thermal protection 105 C (option 125 C); motor rotation CCW; BEC 6.0 V; drag brake disabled (8 levels); drag brake rate level 1 (9 levels); max reverse force 25% (50/75/100%).
- Low-voltage behaviour: output reduces to 50% within 3 s, cut after ~40 s. External temperature must not exceed 90 C. Protections: LVC, overheat, throttle loss, lock-up. Programmed via LED program box. Throttle calibration procedure described (neutral/full fwd/full rev).

### 3.7 Battery Details.png (screenshot of a robu.in product page)
- "Orange 7.4V 10000mAh 35C 2S Lithium Polymer Battery Pack", model "ORANGE 10000 25", 35C/70C, nominal 7.4 V (2S, 7.4-8.4 V), max continuous discharge 350 A, discharge plug XT-60, balance plug JST-XH, 500 charge cycles, weight 480 g (shipping 0.512 kg), dimensions 19 x 7 x 5 cm (as shown; likely shipping/package dims - INFERRED), price Rs 5,665 incl. GST, SKU 1125085, out of stock.
- Note: this is 10000 mAh, not 5200 or 11200 mAh. The CAD contains a "Battery (7.4V 5200Mah 35C 2S) v3" model.

### 3.8 URM37 Ultrasonic Sensor Integration Checklist (.docx; read fully)
- Platform STM32 NUCLEO-F401RE, FreeRTOS + micro-ROS, UART mode, application "Autonomous Vehicle (BFMC)".
- URM37 in UART mode at 115200 baud; 5 V supply (not 3.3 V), common ground, 100 nF + 10 uF decoupling; URM37 TX -> USART RX, RX via level shifter; cable < 15 cm; USART2 recommended, DMA RX.
- FreeRTOS task period 30-50 ms; discard first 2-3 samples; valid 0.10-4.00 m; median filter 3-5 samples.
- micro-ROS node `ultrasonic_front_node`, topic `/ultrasonic/front`, sensor_msgs/Range, ULTRASOUND, FOV ~0.26 rad, frame `ultrasonic_front_link`, 20-30 Hz, time sync via rmw_uros_sync_session().
- Hood mounting: 20-35 cm above ground, 4-7 deg tilt, flush with bumper, misalignment < +/-1 deg, rigid ABS/Al mount with rubber dampers, >=5 cm body-edge clearance. Calibration at 0.5/1.0/1.5 m walls. Use only at low speed; IMU pitch compensation on slopes.
- STATUS: every checkbox is unchecked (template / not yet verified).

## 4. BFMC Powerboard v0.2 (BOM, schematic, Gerbers, description image, photo)

### 4.1 Feature description (Powerboard Details.png, OCR, verbatim-ish)
- Two batteries can be connected at any time (works with one).
- VBAT CURR ADC: ~0.33 V = 0 A, ~2.97 V = 100 A; sensitivity 26.4 mV/A; I(A) = (Vadc - 0.33 V)/0.0264.
- VBAT VOLT ADC: ~1.615 V = 7 V, ~2.908 V = 16 V.
- BOOST ADJUST output configurable 9 V / 12.1 V / 18 V, max 6 A.
- AUX1/2/3: 5 V outputs, max 1 A each.
- RPI supply: 5 V, max recommended 4 A.
- SERVO connector: 6 V, max 5 A.
- Switch must be enabled (short) for current to flow; VBAT LED shows board powered.
- Below 7 V the board shuts itself down (VBAT LED off); replace with a fully charged battery (>= 7.35 V). When off, consumption almost zero.
- Each output (SERVO, RPI, AUX1-3, BOOST) has a status LED; LED off while board on = short-circuit/overcurrent on that connector.
- Idle consumption ~70 mA with nothing connected.
- Photo (powerboard_top_view_no_phoenix) silkscreen: "SERVO +6V", "RPI +5V", "AUX1/2/3 +5V", "BOOST 18V/12V/9V", "VBAT", "ESC", "BAT0"/"BAT1", "BOOST ADJUST", "VBAT VOLT ADC", "VBAT CURR ADC", Infineon + BOSCH logos, "BFMC Powerboard NANO37020609231" (OCR).

### 4.2 Gerbers (BFMC_Powerboard v0.2 Gerbers.zip, downloaded and inspected)
- EAGLE 9.6.2 export 2025-06-19; 6 copper layers; board thickness 1.386 mm; board size 80 x 57 mm (gerber job file; profile outline confirms 80.0 x 57.0 mm). Files: copper_l1..l6, drills.xln, Legend/Paste/Soldermask Top/Bot, Profile_NP.

### 4.3 Schematic PDF
- Single page = sheet 2/3 "DCDC Buck converters", Rev.A, designer A. Kovari, 16/07/2025 (EAGLE). Sheets 1 and 3 are not in the PDF.
- Shows three 5 V rails (VCC_5V_RPI / 5V_AUX_1..3 and VCC_6V_SERVO) built from TPS56A37 buck converters (IC7, IC14, IC16) with 3.3 uH 13 A inductors (L3, L7, L9), 3x22 uF 1210 output caps, and SIP32434 eFuses (IC1, IC6, IC10) on AUX outputs. Design notes: "Output current limit set to 1A" (AUX eFuses), "Soft start set to 4.7ms". Power-good LEDs via 2N7002AKRA.

### 4.4 Full BOM (sheet "BFMC_Powerboard v0.2", Qty | Parts | Value | Package | Description | MPN | cost note | Total price INR)
| Qty | RefDes | Value | Package | Description | MPN | Total (INR) / note |
|---|---|---|---|---|---|---|
| 27 | C1-C13, C31-C33, C60-C64, C83-C85, C101-C103 | 22uF | C1210 | CAP CER 22UF 25V X7R 1210 | CL32A226KAJNNNE | 704.86 |
| 3 | C14, C15, C16 | 220uF | CAP_POL_1010 | CAP ALUM 220UF 20% 35V SMD | 865060557008 (shown as 8.65061E+11) | 289.26 |
| 2 | C17, C18 | 100nF | C0603 | CAP CER 0.1UF 100V X7R 0603 | CL10B104KC8NNNC | 14.56 |
| 22 | C19, C21, C24, C25, C27, C30, C35-C37, C41, C53, C54, C65, C66, C68, C78, C80, C96, C98, C22, C23, C47 | 100nF | C0402 | CAP CER 0.1UF 25V X7R 0402 | CL05B104KA5NNNC | 4 |
| 1 | C20 | 4.7uF | C0603 | CAP CER 4.7UF 25V X5R 0603 | C1608X5R1E475K080AC | 20.92 |
| 3 | C22, C23, C47 | TBD | C0402 | CAP CER 0.1UF 25V X7R 0402 | CL05B104KA5NNNC | 21.84 (duplicate of above line) |
| 6 | C26, C28, C79, C81, C97, C99 | 10uF | C0805 | CAP CER 10UF 25V X5R 0805 | GRM21BR61E106KA73K | 87.3 |
| 3 | C29, C82, C100 | 150pF | C0402 | CAP CER 150PF 50V C0G 0402 | GCM1555C1H151JA16J | 27.3 |
| 3 | C34, C86, C104 | 47nF | C0402 | CAP CER 0.047UF 25V X7R 0402 | CL05B473KA5NNNC | "(Required in high qty.)" |
| 4 | C38, C39, C43, C44 | 10nF | C0402 | CAP CER 10NF 50V X7R 0402 | GCM155R71H103KA55D | 36.4 |
| 2 | C40, C45 | TBD | C0402 | CAP CER 10NF 50V X7R 0402 | GCM155R71H103KA55D | 18.2 |
| 2 | C42, C46 | 33nF | C0402 | CAP CER 0.033UF 50V X7R 0402 | CGA2B3X7R1H333K050BB | 18.2 |
| 2 | C55, C67 | 15nF | C0402 | CAP CER 15NF 50V X7R 0402 | GRM155R71H153KA12J | 18.2 |
| 1 | C56 | 100pF | C0402 | CAP CER 100PF 50V C0G 0402 | GRM1555C1H101JA01D | 9.1 |
| 1 | C57 | DNM | C0402 | CAP CER 47PF 50V C0G 0402 | GJM1555C1H470FB01D | 11.82 |
| 2 | C58, C59 | 1nF | C0402 | CAP CER 1000PF 50V C0G 0402 | GRM1555C1H102JA01D | 18.2 |
| 2 | D1, D2 | BAS140W | SOD323-R | DIODE SCHOTTKY 40V 120MA | BAS140WE6327HTSA1 | (Not in Stock) |
| 3 | IC1, IC6, IC10 | SIP32434 | DFN10-3X3 | IC EFUSE 23V 6A 0.033R | SIP32434ADN-T1E4 | 387.48 |
| 1 | IC11 | TPS70933DRVR | WSON6 2x2 | IC REG LINEAR 3.3V 150MA | TPS70933DRVR | 31 (Robu + shipping) |
| 1 | IC2 | LTC3787 | QFN28 4x5 | IC REG CTRLR BOOST (polyphase synchronous boost controller) | LTC3787EUFD | 993.29 |
| 2 | IC3, IC8 | LM74900Q | QFN24 4x4 | IC IDEAL DIODE CTRL (input protection / battery OR-ing, INFERRED) | LM74900QRGERQ1 | 740.42 |
| 4 | IC4, IC9, IC12, IC13 | TLV9001IDCKR | SC70-5 | IC OPAMP CMOS 1 CIRCUIT | TLV9001SIDCKR | 145.52 |
| 1 | IC5 | ACS72981LLRATR-100U3 | ACS72981 | IC CURRENT SENSOR 100A LINEAR HALL EFFECT | ACS72981LLRATR-100U3 | Mouser (shipping extra) |
| 3 | IC7, IC14, IC16 | TPS56A37 | VQFN-HR | IC REG BUCK ADJ 10A | TPS56A37RPAR | 788.64 |
| 2 | L1, L2 | 3.5uH | 7447709003 | FIXED IND 3.5UH 11A 9 MOHM SMD (boost inductors, INFERRED) | 7447709003 | 467.54 |
| 3 | L3, L7, L9 | 3.3uH | EXLA1V0705 | IND MOLDED SHLD 3.3UH 10.0A (buck inductors; schematic says 13A) | EXLA1V0705-3R3-R | 259.23 |
| 7 | LED1-LED7 | YELLOW | 0603 | LED YELLOW 0603 | 150060YS75000 | mouser |
| 8 | Q1-Q8 | IAUC100N04S6N028 | PG-TDSON-8 | NMOS 40V 100A 62W | IAUC100N04S6N028 | 1084.24 |
| 3 | Q9, Q10, Q11 | 2N7002AKRA | DFN1412-6 | MOSFET 2N-CH 60V 0.32A | 2N7002AKRA-QZ | 81.87 |
| 23 | R1, R3, R10-R14, R22, R23, R29, R40, R55, R57, R59, R63, R68, R71, R73, R75, R77, R80, R90, R102 | 10k | 0402 | RES 10K 1% | RC0402FR-1310KL | 14.65 |
| 6 | R15, R37, R62, R78, R87, R99 | 30k | 0402 | RES 30K 1% | RC0402FR-1330KL | 54.6 |
| 4 | R17, R31, R32, R33 | TBD | 0402 | RES 1K 1% | RC0402FR-131KL | 36.4 |
| 2 | R19, R46 | TBD | 0402 | RES 49.9R 1% | RC0402FR-1349R9L | 18.2 |
| 2 | R2, R30 | 0.001R | CRS272 (2725) | RES SHUNT 0.001R 7W 1% | CST272FK-13-R001AA | mouser |
| 8 | R20, R21, R38, R47, R54, R61, R88, R100 | 100k | 0402 | RES 100K 1% | RC0402FR-13100KL | 72.8 |
| 1 | R24 | 140k | 0402 | RES 140K 1% | RC0402FR-13140KL | 9.1 |
| 2 | R25, R43 | 90.9k | 0402 | RES 90.9K 1% | RC0402FR-0790K9L | 18.2 |
| 1 | R26 | 64.9k | 0402 | RES 64.9K 1% | RC0402FR-1364K9L | 9.1 |
| 4 | R27, R28, R53, R56 | 10R | 0402 | RES 10R 1% | RC0402FR-1310RL | 36.4 |
| 3 | R39, R89, R101 | 52.3k | 0402 | RES 52.3K 1% | RC0402FR-1352K3L | 27.3 |
| 3 | R4, R66, R69 | DNM | 0402 | RES 10K 1% | RC0402FR-1310KL | 27.3 |
| 2 | R41, R91 | 73.2k | 0402 | RES 73.2K 1% | RC0402FR-1373K2L | 18.2 |
| 5 | R42, R45, R50, R92, R104 | 49.9R | 0402 | RES 49.9R 1% | RC0402FR-1349R9L | 45.5 |
| 8 | R44, R51, R58, R60, R64, R72, R74, R76 | 5.1k | 0402 | RES 5.1K 1% | RC0402FR-135K1L | 72.8 |
| 2 | R48, R83 | 4.53k | 0402 | RES 4.53K 1% | RC0402FR-074K53L | 18.2 |
| 3 | R49, R79, R81 | 1k | 0402 | RES 1K 1% | RC0402FR-131KL | 27.3 |
| 4 | R5, R52, R82, R84 | 8.87k | 0402 | RES 8.87K 1% | RC0402FR-078K87L | 36.4 |
| 2 | R6, R7 | 0.004R | R2512 | RES 0.004R 1% 2W 2512 | CRF2512-FZ-R004ELF | 141.9 |
| 3 | R65, R67, R70 | 12.1k | 0402 | RES 12.1K 1% | RC0402FR-0712K1L | 27.3 |
| 2 | R8, R18 | 0R | 0402 | RES 0R jumper | RC0402JR-100RL | 2198.09 = "Mouser (Total of all mouser components)" |
| 2 | R9, R16 | DNM | 0402 | RES 0R jumper | RC0402JR-100RL | mouser |
| 1 | SW1 | M2021BB1W01 | - | SWITCH TOGGLE DPST 6A 125V | M2021BB1W01 | (Not available) |
| 2 | X1, X2 | XT60PB-M | XT60PB | CONN XT-60 MALE THT (battery inputs, INFERRED) | XT60PB-M | (Not available) |
| 1 | X3 | XT60PB-F | XT60PB | CONN XT-60 FEMALE THT (ESC output, INFERRED) | XT60PB-F | (Not available) |
| 14 | X4-X17 | ZFKDSA1-W-6,35 | 1704994 | TERM BLOCK 1POS 45DEG PCB (Phoenix) | 1704994 | 916.87 |
| 1 | PCB | - | - | - | - | 10106 |
| - | totals row | - | - | - | - | "235" (qty-like total), no grand-total price given |
- Second and third sheets ("Stocks Order", "Order") repeat the BOM with columns Stock / 10PCS / Qty: quantities for a 10-board build (e.g. 270x 22uF, 80x IAUC100N04S6N028, 30x TPS56A37, 10x LTC3787, 10x ACS72981). INFERRED: the team was planning to build/order up to 10 boards.
- Regulator/current summary: TPS56A37 10 A bucks x3 (5 V RPI, 5 V AUX, 6 V SERVO, INFERRED mapping from schematic); SIP32434 eFuse 23 V 6 A x3 (AUX 1 A limit set); LTC3787 boost controller with 8x 40 V/100 A MOSFETs + 3.5 uH 11 A inductors (BOOST 9/12.1/18 V, 6 A); LM74900Q ideal-diode controllers x2 (two battery inputs); ACS72981 100 A Hall current sensor + 0.001 R/0.004 R shunts; TPS70933 3.3 V 150 mA LDO (logic/LEDs).

## 5. Car mounts, status, measured dimensions/weights
- No measured car dimensions or weights, mount drawings, test logs or status notes exist in this folder.
- Mount-related evidence is only CAD file names (section 2b): IMU support (v16), Stm32 supports, PDB support (v4) + Power Distribution Board Support (v6), case holders front (v5)/back, battery holder/limiter/case/terminals/washer, servo fixing, Final Mount (v5), sponge + sponge holder, clip. Version numbers suggest iterated designs (INFERRED).
- Planned (not verified) URM37 ultrasonic hood mount: 20-35 cm height, 4-7 deg tilt, flush with bumper (checklist all unchecked).
- Component dimensions/weights from datasheets: Jetson dev kit 103 x 90.5 x 34.77 mm, 0.175 kg; QuicRun Fusion SE 36 x 58.1 mm, 201 g; Powerboard PCB 80 x 57 mm x 1.386 mm (6-layer); Orange 2S 10000 mAh LiPo 480 g (page screenshot).
- Possible inconsistencies to flag: battery screenshot = 10000 mAh, CAD battery = 5200 mAh; CAD has RealSense D435 (not D455/D435i); CAD has both BNO055 and BNO085; Powerboard drops out below 7 V (2S LiPo nominal 7.4 V) and requires >= 7.35 V to restart; QuicRun default BEC 6.0 V / 4 A; powerboard SERVO rail is 6 V / 5 A.

## 6. Not opened / limitations
- Final+Assembly.dwg (34 MB), .stl (119 MB), .f3z (70 MB): not downloaded by instruction (large CAD).
- 526 Inventor .ipt/.iam files: binaries, names only (by instruction); no mass/dimension properties extracted.
- IMU Datasheet-2.pdf (BNO055, ~106 pp) and stm32f401re -1.pdf (138 pp): read_file_content returns only the first 80 pages; remaining pages (e.g. BNO055 I2C address/pin tables p.89-100, STM32 electrical/package sections) not read. Full download not attempted (2-3 MB).
- BFMC_Powerboard v0.2 Schematic.pdf contains only sheet 2/3 (buck converters); sheets 1/3 and 3/3 are absent from Drive.
- Gerbers zip: only job file and board outline inspected (copper not rendered).
- Images were read via Drive OCR; OCR has errors (e.g. Cyrillic garbage, "Powerhoarn").
