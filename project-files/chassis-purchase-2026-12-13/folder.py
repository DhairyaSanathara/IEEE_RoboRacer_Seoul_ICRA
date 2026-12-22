import json, os
KB="/mnt/project-files/knowledge-base/03_datasheets/pdfs"
OUTD="/mnt/project-files/chassis-purchase-2026-12-13"
WBN="RoboRacer_Chassis_Purchase_Comparison_2026-12-13.xlsx"
# (device subfolder, source path or None (already on device), filename, description)
F=[
("01_Workbook", f"{OUTD}/{WBN}", WBN, "THE comparison workbook: Summary & Decision, Full chassis, Parts, Aluminium chassis (Config B), Rules, Verification checklist, Cost cap, Links"),
("02_Rules_and_Reports", "/mnt/project-files/master-plan/roboracer-general-rules-3.2026-draft_as-posted-2026-12-08.txt", "ICRA2027_General_Rules_v3.2026-draft_2026-12-08.txt", "Competition rules text (size band, torque, battery, bumper, signature box, cost cap)"),
("02_Rules_and_Reports", "/mnt/project-files/reports/report3/RoboRacer_ICRA2027_Report3_Vehicle_Development_Dossier_Rev1.1.pdf", "Report3_Vehicle_Development_Dossier_Rev1.1.pdf", "Report 3 Rev 1.1 (source of the chassis options, PO list, Config A/B plan)"),
("02_Rules_and_Reports", "/mnt/project-files/knowledge-base/03_datasheets/motor_torque_rule_check.md", "motor_torque_rule_check.md", "Torque rule maths: min ~3184 KV at 100 A"),
("02_Rules_and_Reports", "/mnt/project-files/chassis-sourcing-2026-12-13/genuine-chassis-sellers-2026-12-13.md", "genuine-chassis-sellers-and-metal-chassis-2026-12-13.md", "Seller research 13 Dec: Cinerigs, eBay landed costs, metal chassis options"),
("02_Rules_and_Reports", "/mnt/project-files/master-plan/master-status-and-plan-2026-12-09.md", "master-status-and-plan-2026-12-09.md", "Master plan 9 Dec (chassis shortlist history)"),
("03_Full_Chassis_Manuals/Traxxas_Slash_4x4", f"{KB}/chassis_traxxas/traxxas_slash_4x4_vxl_68086-4_owners_manual_EN.pdf", "Slash_4x4_VXL_68086-4_owners_manual_EN.pdf", "Slash 4x4 VXL owner's manual"),
("03_Full_Chassis_Manuals/Traxxas_Slash_4x4", f"{KB}/chassis_traxxas/traxxas_slash_4x4_brushless_68454-4_owners_manual_EN.pdf", "Slash_4x4_Brushless_VX3_68454-4_owners_manual_EN.pdf", "Slash 4X4 Brushless VX3 owner's manual"),
("03_Full_Chassis_Manuals/Traxxas_Slash_4x4", f"{KB}/chassis_traxxas/traxxas_slash_4x4_vxl_68286-4_parts_exploded.pdf", "Slash_4x4_VXL_68286-4_parts_exploded_view.pdf", "Exploded views + part numbers (use for spares)"),
("03_Full_Chassis_Manuals/Traxxas_Slash_4x4", f"{KB}/chassis_traxxas/traxxas_slash_4x4_vxl_68286-4_box_sheet.pdf", "Slash_4x4_VXL_68286-4_box_sheet.pdf", "Box sheet / specs"),
("03_Full_Chassis_Manuals/Traxxas_Slash_4x4", f"{KB}/chassis_traxxas/traxxas_slash_4x4_68054-1_parts_exploded.pdf", "Slash_4x4_68054-1_parts_exploded_view.pdf", "Older Slash 4x4 exploded view"),
("03_Full_Chassis_Manuals/Other_brands", None, "TeamAssociated_Pro4_SC10_RTR_manual_20530.pdf", "Team Associated Pro4 SC10 manual (new option C17)"),
("03_Full_Chassis_Manuals/Other_brands", None, "Tekno_SCT410-2.0_instructions.pdf", "Tekno SCT410 2.0 aluminium-chassis kit instructions (new option C19)"),
("04_Parts_Datasheets/Motor_ESC", f"{KB}/motor_esc/traxxas_velineon_3500_3351R_manual.pdf", "Traxxas_Velineon_3500_3351R_manual.pdf", "Velineon 3500 KV motor"),
("04_Parts_Datasheets/Motor_ESC", f"{KB}/motor_esc/traxxas_velineon_3500_rebuild_KC2326.pdf", "Traxxas_Velineon_3500_rebuild_KC2326.pdf", "Velineon rebuild sheet"),
("04_Parts_Datasheets/Motor_ESC", f"{KB}/motor_esc/hobbywing_quicrun_fusion_se_manual.pdf", "Hobbywing_QuicRun_Fusion_SE_manual.pdf", "Car1 motor/ESC (fails torque rule)"),
("04_Parts_Datasheets/Motor_ESC", f"{KB}/motor_esc/hobbywing_quicrun_fusion_se_leaflet.pdf", "Hobbywing_QuicRun_Fusion_SE_leaflet.pdf", "Car1 motor/ESC leaflet"),
("04_Parts_Datasheets/Power", f"{KB}/motor_esc/f1tenth_powerboard_v10_1_user_manual.pdf", "F1TENTH_powerboard_v10.1_user_manual.pdf", "F1TENTH power board"),
("04_Parts_Datasheets/Compute", f"{KB}/compute/jetson_orin_nano_series_modules_datasheet_DS-11105_v1.7.pdf", "Jetson_Orin_Nano_modules_datasheet_DS-11105_v1.7.pdf", "Orin Nano module"),
("04_Parts_Datasheets/Compute", f"{KB}/compute/jetson_orin_nano_devkit_carrier_board_spec.pdf", "Jetson_Orin_Nano_devkit_carrier_spec_SP-11324.pdf", "Carrier board incl. mounting drawings"),
("04_Parts_Datasheets/Camera", f"{KB}/camera/realsense_D400_series_datasheet_Mar2026.pdf", "RealSense_D400_series_datasheet_Mar2026.pdf", "D435i / D455"),
("04_Parts_Datasheets/MCU_STM32", f"{KB}/mcu_stm32/nucleo-f401re_data_brief.pdf", "NUCLEO-F401RE_data_brief.pdf", "Nucleo board"),
("04_Parts_Datasheets/MCU_STM32", f"{KB}/mcu_stm32/stm32_nucleo64_UM1724_user_manual.pdf", "STM32_Nucleo64_UM1724_user_manual.pdf", "Nucleo-64 manual"),
("04_Parts_Datasheets/MCU_STM32", f"{KB}/mcu_stm32/stm32f401re_datasheet.pdf", "STM32F401RE_datasheet.pdf", "MCU datasheet"),
("05_Design_Files/Config_B_own_aluminium_chassis", "/mnt/project-files/rr27-chassis/RR27_finalcar_revD.zip", "RR27_finalcar_revD.zip", "Current 3D master rev D: STEP, DXF, Fusion script, parts list (plates CP01-CP15)"),
("05_Design_Files/Config_B_own_aluminium_chassis", "/mnt/project-files/rr27-chassis/finalcar_revD/RR27_finalcar_revD_parts_list.xlsx", "RR27_finalcar_revD_parts_list.xlsx", "Rev D parts list (plates, hardware, kept Traxxas parts)"),
("05_Design_Files/Config_B_own_aluminium_chassis", "/mnt/project-files/rr27-chassis/manufacturing/RR27_chassis_drawings.pdf", "RR27_plate_chassis_revA_drawings.pdf", "Plate chassis rev A drawings (estimated, not for cutting)"),
("05_Design_Files/Config_B_own_aluminium_chassis", "/mnt/project-files/rr27-chassis/manufacturing/RR27_chassis_manufacturing.zip", "RR27_plate_chassis_revA_manufacturing.zip", "Rev A STEP/DXF/Fusion package"),
("05_Design_Files/Acrylic_mockup", "/mnt/project-files/rr27-chassis/RR27_acrylic_laser_v1.zip", "RR27_acrylic_laser_v1.zip", "Acrylic laser-cut DXF pack (fit trials)"),
("05_Design_Files/Slash_reference", "/mnt/project-files/rr27-chassis/slash_detailed/Slash_4x4_VXL_parts_and_spares.xlsx", "Slash_4x4_VXL_parts_and_spares.xlsx", "Every Slash part + spares to keep"),
("05_Design_Files/Slash_reference", "/mnt/project-files/ready-made-chassis/chassis_base_cad_files.zip", "ready-made_chassis_base_CAD_F1TENTH_deck_TUM_mounts.zip", "F1TENTH deck (MIT) + TUM Slash mounts (STEP)"),
("05_Design_Files/Slash_reference", "/mnt/project-files/rr27-chassis/plan/RR27_car1_buy_list_India.xlsx", "RR27_car1_buy_list_India.xlsx", "Earlier India buy list"),
("06_Vendor_Quotes", f"{OUTD}/vendor_quotes_README.txt", "README.txt", "Save WhatsApp/e-mail quotes and invoices here"),
("07_Links", f"{OUTD}/all_links.md", "all_links.md", "Every Report 3 link + new links, by category"),
("", f"{OUTD}/READ_ME_FIRST.txt", "READ_ME_FIRST.txt", "Start here"),
]
rows=[]
for sub, src, name, desc in F:
    size = os.path.getsize(src) if src and os.path.exists(src) else None
    rows.append([sub or "(top)", name, desc, f"{size/1e6:.1f} MB" if size else ""])
json.dump(rows, open("/home/user/build/folder_index.json","w"))
json.dump(F, open("/home/user/build/folder_files.json","w"))
print(len(F))
