"""مولّد تلقائياً — مكتبة probefs لـ APL.

مكتبة probefs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية probefs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PROBEFS_FUNCS = {
    "بروبيفس_إعداد_إعداد_مسار": "probefs.config.config_path",
    "بروبيفس_إعداد_ثيميس_دير": "probefs.config.themes_dir",
    "بروبيفس_إعداد_حمّل_إعداد": "probefs.config.load_config",
    "بروبيفس_إعداد_حمّل_سفتب_هوستس": "probefs.config.load_sftp_hosts",
    "بروبيفس_إعداد_ساف_سفتب_هوست": "probefs.config.save_sftp_host",
    "بروبيفس_إعداد_سفتب_هوستس_مسار": "probefs.config.sftp_hosts_path",
    "بروبيفس_إعداد_ينيت_إعداد_دير": "probefs.config.init_config_dir",
    "بروبيفس_اب_بروب_FS_اب": "probefs.app.ProbeFSApp",
    "بروبيفس_اب_بروب_FS_اب_عند_ماونت": "probefs.app.ProbeFSApp.on_mount",
    "بروبيفس_اب_مين": "probefs.app.main",
    "بروبيفس_ثيم_بويلتين_حمّل_كل_بويلتين_ثيميس": "probefs.theme.builtin.load_all_builtin_themes",
    "بروبيفس_ثيم_لودير_ثيم_فاليداتيون_خطأ": "probefs.theme.loader.ThemeValidationError",
    "بروبيفس_ثيم_لودير_ثيم_لودير": "probefs.theme.loader.ThemeLoader",
    "بروبيفس_ثيم_لودير_ثيم_لودير_حمّل": "probefs.theme.loader.ThemeLoader.load",
    "بروبيفس_ثيم_لودير_ثيم_لودير_حمّل_فروم_نص": "probefs.theme.loader.ThemeLoader.load_from_string",
    "بروبيفس_رينديرينج_كولومنس_بويلد_رو": "probefs.rendering.columns.build_row",
    "بروبيفس_رينديرينج_ميتاداتا_جلب_كاتيجوري": "probefs.rendering.metadata.get_category",
    "بروبيفس_رينديرينج_ميتاداتا_فورمات_متيم": "probefs.rendering.metadata.format_mtime",
    "بروبيفس_رينديرينج_ميتاداتا_هومان_حجم": "probefs.rendering.metadata.human_size",
    "بروبيفس_رينديرينج_ميتاداتا_ويد_إلى_اسم": "probefs.rendering.metadata.uid_to_name",
    "بروبيفس_سكرينس_سفتب_SFTP_سكرين": "probefs.screens.sftp.SFTPScreen",
    "بروبيفس_سكرينس_سفتب_SFTP_سكرين_اكتيون_ترانسفير": "probefs.screens.sftp.SFTPScreen.action_transfer",
    "بروبيفس_سكرينس_سفتب_SFTP_سكرين_اكتيون_سويتش_بان": "probefs.screens.sftp.SFTPScreen.action_switch_pane",
    "بروبيفس_سكرينس_سفتب_SFTP_سكرين_اكتيون_كورسور_دون": "probefs.screens.sftp.SFTPScreen.action_cursor_down",
    "بروبيفس_سكرينس_سفتب_SFTP_سكرين_اكتيون_كورسور_وب": "probefs.screens.sftp.SFTPScreen.action_cursor_up",
    "بروبيفس_سكرينس_سفتب_SFTP_سكرين_اكتيون_كونيكت": "probefs.screens.sftp.SFTPScreen.action_connect",
    "بروبيفس_سكرينس_سفتب_SFTP_سكرين_اكتيون_ليف": "probefs.screens.sftp.SFTPScreen.action_leave",
    "بروبيفس_سكرينس_سفتب_SFTP_سكرين_اكتيون_ليف_دير": "probefs.screens.sftp.SFTPScreen.action_leave_dir",
    "بروبيفس_سكرينس_سفتب_SFTP_سكرين_اكتيون_ينتير_دير": "probefs.screens.sftp.SFTPScreen.action_enter_dir",
    "بروبيفس_سكرينس_سفتب_SFTP_سكرين_تشيك_اكتيون": "probefs.screens.sftp.SFTPScreen.check_action",
    "بروبيفس_سكرينس_سفتب_SFTP_سكرين_عند_ديريكتوري_قائمة_ينتري_سيليكتيد": "probefs.screens.sftp.SFTPScreen.on_directory_list_entry_selected",
    "بروبيفس_سكرينس_سفتب_SFTP_سكرين_عند_ديريكتوري_قائمة_ينتري_هيغليغتيد": "probefs.screens.sftp.SFTPScreen.on_directory_list_entry_highlighted",
    "بروبيفس_سكرينس_سفتب_SFTP_سكرين_عند_ماونت": "probefs.screens.sftp.SFTPScreen.on_mount",
    "بروبيفس_سكرينس_سفتب_SFTP_سكرين_عند_ونماونت": "probefs.screens.sftp.SFTPScreen.on_unmount",
    "بروبيفس_سكرينس_سفتب_SFTP_سكرين_كومبوس": "probefs.screens.sftp.SFTPScreen.compose",
    "بروبيفس_سكرينس_مين_ديريكتوري_حمّل_فيليد": "probefs.screens.main.DirectoryLoadFailed",
    "بروبيفس_سكرينس_مين_ديريكتوري_لوديد": "probefs.screens.main.DirectoryLoaded",
    "بروبيفس_سكرينس_مين_مين_سكرين": "probefs.screens.main.MainScreen",
    "بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_اباوت": "probefs.screens.main.MainScreen.action_about",
    "بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_احذف": "probefs.screens.main.MainScreen.action_delete",
    "بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_افتح_افتراضي": "probefs.screens.main.MainScreen.action_open_default",
    "بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_انسخ": "probefs.screens.main.MainScreen.action_copy",
    "بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_انسخ_مسار": "probefs.screens.main.MainScreen.action_copy_path",
    "بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_توجل_هيدين": "probefs.screens.main.MainScreen.action_toggle_hidden",
    "بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_جديد_دير": "probefs.screens.main.MainScreen.action_new_dir",
    "بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_جديد_ملف": "probefs.screens.main.MainScreen.action_new_file",
    "بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_جو_باك": "probefs.screens.main.MainScreen.action_go_back",
    "بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_جو_فوروارد": "probefs.screens.main.MainScreen.action_go_forward",
    "بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_جوتو": "probefs.screens.main.MainScreen.action_goto",
    "بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_رتّب": "probefs.screens.main.MainScreen.action_sort",
    "بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_رينام": "probefs.screens.main.MainScreen.action_rename",
    "بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_سفتب": "probefs.screens.main.MainScreen.action_sftp",
    "بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_شيل": "probefs.screens.main.MainScreen.action_shell",
    "بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_صفّي": "probefs.screens.main.MainScreen.action_filter",
    "بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_كورسور_دون": "probefs.screens.main.MainScreen.action_cursor_down",
    "بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_كورسور_وب": "probefs.screens.main.MainScreen.action_cursor_up",
    "بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_ليف_دير": "probefs.screens.main.MainScreen.action_leave_dir",
    "بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_موف": "probefs.screens.main.MainScreen.action_move",
    "بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_هيلب": "probefs.screens.main.MainScreen.action_help",
    "بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_ينتير_دير": "probefs.screens.main.MainScreen.action_enter_dir",
    "بروبيفس_سكرينس_مين_مين_سكرين_تشيك_اكتيون": "probefs.screens.main.MainScreen.check_action",
    "بروبيفس_سكرينس_مين_مين_سكرين_عند_ديريكتوري_حمّل_فيليد": "probefs.screens.main.MainScreen.on_directory_load_failed",
    "بروبيفس_سكرينس_مين_مين_سكرين_عند_ديريكتوري_قائمة_ينتري_سيليكتيد": "probefs.screens.main.MainScreen.on_directory_list_entry_selected",
    "بروبيفس_سكرينس_مين_مين_سكرين_عند_ديريكتوري_قائمة_ينتري_هيغليغتيد": "probefs.screens.main.MainScreen.on_directory_list_entry_highlighted",
    "بروبيفس_سكرينس_مين_مين_سكرين_عند_ديريكتوري_لوديد": "probefs.screens.main.MainScreen.on_directory_loaded",
    "بروبيفس_سكرينس_مين_مين_سكرين_عند_صفّي_بار_صفّي_تشانجيد": "probefs.screens.main.MainScreen.on_filter_bar_filter_changed",
    "بروبيفس_سكرينس_مين_مين_سكرين_عند_صفّي_بار_صفّي_سوبميتيد": "probefs.screens.main.MainScreen.on_filter_bar_filter_submitted",
    "بروبيفس_سكرينس_مين_مين_سكرين_عند_صفّي_بار_صفّي_كليريد": "probefs.screens.main.MainScreen.on_filter_bar_filter_cleared",
    "بروبيفس_سكرينس_مين_مين_سكرين_عند_ماونت": "probefs.screens.main.MainScreen.on_mount",
    "بروبيفس_سكرينس_مين_مين_سكرين_كومبوس": "probefs.screens.main.MainScreen.compose",
    "بروبيفس_فس_بروب_فس_بروب_FS": "probefs.fs.probe_fs.ProbeFS",
    "بروبيفس_فس_بروب_فس_بروب_FS_أغلق": "probefs.fs.probe_fs.ProbeFS.close",
    "بروبيفس_فس_بروب_فس_بروب_FS_افتح_اقرأ": "probefs.fs.probe_fs.ProbeFS.open_read",
    "بروبيفس_فس_بروب_فس_بروب_FS_افتح_اكتب": "probefs.fs.probe_fs.ProbeFS.open_write",
    "بروبيفس_فس_بروب_فس_بروب_FS_افتح_ويث_افتراضي": "probefs.fs.probe_fs.ProbeFS.open_with_default",
    "بروبيفس_فس_بروب_فس_بروب_FS_اقرأ_ارتشيف_ليستينج": "probefs.fs.probe_fs.ProbeFS.read_archive_listing",
    "بروبيفس_فس_بروب_فس_بروب_FS_اقرأ_بدف_نص": "probefs.fs.probe_fs.ProbeFS.read_pdf_text",
    "بروبيفس_فس_بروب_فس_بروب_FS_اقرأ_نص": "probefs.fs.probe_fs.ProbeFS.read_text",
    "بروبيفس_فس_بروب_فس_بروب_FS_انسخ": "probefs.fs.probe_fs.ProbeFS.copy",
    "بروبيفس_فس_بروب_فس_بروب_FS_انسخ_إلى_كليبورد": "probefs.fs.probe_fs.ProbeFS.copy_to_clipboard",
    "بروبيفس_فس_بروب_فس_بروب_FS_تراش": "probefs.fs.probe_fs.ProbeFS.trash",
    "بروبيفس_فس_بروب_فس_بروب_FS_جديد_دير": "probefs.fs.probe_fs.ProbeFS.new_dir",
    "بروبيفس_فس_بروب_فس_بروب_FS_جديد_ملف": "probefs.fs.probe_fs.ProbeFS.new_file",
    "بروبيفس_فس_بروب_فس_بروب_FS_ديسك_وساج": "probefs.fs.probe_fs.ProbeFS.disk_usage",
    "بروبيفس_فس_بروب_فس_بروب_FS_رينام": "probefs.fs.probe_fs.ProbeFS.rename",
    "بروبيفس_فس_بروب_فس_بروب_FS_لس": "probefs.fs.probe_fs.ProbeFS.ls",
    "بروبيفس_فس_بروب_فس_بروب_FS_معلومات": "probefs.fs.probe_fs.ProbeFS.info",
    "بروبيفس_فس_بروب_فس_بروب_FS_موف": "probefs.fs.probe_fs.ProbeFS.move",
    "بروبيفس_فس_بروب_فس_بروب_FS_هوم": "probefs.fs.probe_fs.ProbeFS.home",
    "بروبيفس_فس_بروب_فس_بروب_FS_يسدير": "probefs.fs.probe_fs.ProbeFS.isdir",
    "بروبيفس_فس_بروب_فس_بروب_FS_يكسيستس": "probefs.fs.probe_fs.ProbeFS.exists",
    "بروبيفس_كور_ملف_ماناجير_ملف_ماناجير_كور": "probefs.core.file_manager.FileManagerCore",
    "بروبيفس_كور_ملف_ماناجير_ملف_ماناجير_كور_اسيند": "probefs.core.file_manager.FileManagerCore.ascend",
    "بروبيفس_كور_ملف_ماناجير_ملف_ماناجير_كور_التالي_رتّب_نمط": "probefs.core.file_manager.FileManagerCore.next_sort_mode",
    "بروبيفس_كور_ملف_ماناجير_ملف_ماناجير_كور_جو_باك": "probefs.core.file_manager.FileManagerCore.go_back",
    "بروبيفس_كور_ملف_ماناجير_ملف_ماناجير_كور_جو_فوروارد": "probefs.core.file_manager.FileManagerCore.go_forward",
    "بروبيفس_كور_ملف_ماناجير_ملف_ماناجير_كور_جومب_إلى": "probefs.core.file_manager.FileManagerCore.jump_to",
    "بروبيفس_كور_ملف_ماناجير_ملف_ماناجير_كور_ديسيند": "probefs.core.file_manager.FileManagerCore.descend",
    "بروبيفس_ويدجيتس_بريفيو_بان_بريفيو_بان": "probefs.widgets.preview_pane.PreviewPane",
    "بروبيفس_ويدجيتس_بريفيو_بان_بريفيو_بان_شو_ينتري": "probefs.widgets.preview_pane.PreviewPane.show_entry",
    "بروبيفس_ويدجيتس_بريفيو_بان_بريفيو_بان_كومبوس": "probefs.widgets.preview_pane.PreviewPane.compose",
    "بروبيفس_ويدجيتس_ديالوجس_اباوت_ديالوج": "probefs.widgets.dialogs.AboutDialog",
    "بروبيفس_ويدجيتس_ديالوجس_اباوت_ديالوج_عند_بوتون_بريسيد": "probefs.widgets.dialogs.AboutDialog.on_button_pressed",
    "بروبيفس_ويدجيتس_ديالوجس_اباوت_ديالوج_عند_مفتاح": "probefs.widgets.dialogs.AboutDialog.on_key",
    "بروبيفس_ويدجيتس_ديالوجس_اباوت_ديالوج_كومبوس": "probefs.widgets.dialogs.AboutDialog.compose",
    "بروبيفس_ويدجيتس_ديالوجس_كونفيرم_ديالوج": "probefs.widgets.dialogs.ConfirmDialog",
    "بروبيفس_ويدجيتس_ديالوجس_كونفيرم_ديالوج_عند_بوتون_بريسيد": "probefs.widgets.dialogs.ConfirmDialog.on_button_pressed",
    "بروبيفس_ويدجيتس_ديالوجس_كونفيرم_ديالوج_عند_مفتاح": "probefs.widgets.dialogs.ConfirmDialog.on_key",
    "بروبيفس_ويدجيتس_ديالوجس_كونفيرم_ديالوج_كومبوس": "probefs.widgets.dialogs.ConfirmDialog.compose",
    "بروبيفس_ويدجيتس_ديالوجس_كونيكت_ديالوج": "probefs.widgets.dialogs.ConnectDialog",
    "بروبيفس_ويدجيتس_ديالوجس_كونيكت_ديالوج_عند_بوتون_بريسيد": "probefs.widgets.dialogs.ConnectDialog.on_button_pressed",
    "بروبيفس_ويدجيتس_ديالوجس_كونيكت_ديالوج_عند_سيليكت_تشانجيد": "probefs.widgets.dialogs.ConnectDialog.on_select_changed",
    "بروبيفس_ويدجيتس_ديالوجس_كونيكت_ديالوج_عند_ماونت": "probefs.widgets.dialogs.ConnectDialog.on_mount",
    "بروبيفس_ويدجيتس_ديالوجس_كونيكت_ديالوج_عند_مفتاح": "probefs.widgets.dialogs.ConnectDialog.on_key",
    "بروبيفس_ويدجيتس_ديالوجس_كونيكت_ديالوج_عند_ينبوت_سوبميتيد": "probefs.widgets.dialogs.ConnectDialog.on_input_submitted",
    "بروبيفس_ويدجيتس_ديالوجس_كونيكت_ديالوج_كومبوس": "probefs.widgets.dialogs.ConnectDialog.compose",
    "بروبيفس_ويدجيتس_ديالوجس_هيلب_ديالوج": "probefs.widgets.dialogs.HelpDialog",
    "بروبيفس_ويدجيتس_ديالوجس_هيلب_ديالوج_عند_بوتون_بريسيد": "probefs.widgets.dialogs.HelpDialog.on_button_pressed",
    "بروبيفس_ويدجيتس_ديالوجس_هيلب_ديالوج_عند_مفتاح": "probefs.widgets.dialogs.HelpDialog.on_key",
    "بروبيفس_ويدجيتس_ديالوجس_هيلب_ديالوج_كومبوس": "probefs.widgets.dialogs.HelpDialog.compose",
    "بروبيفس_ويدجيتس_ديالوجس_ينبوت_ديالوج": "probefs.widgets.dialogs.InputDialog",
    "بروبيفس_ويدجيتس_ديالوجس_ينبوت_ديالوج_عند_بوتون_بريسيد": "probefs.widgets.dialogs.InputDialog.on_button_pressed",
    "بروبيفس_ويدجيتس_ديالوجس_ينبوت_ديالوج_عند_ماونت": "probefs.widgets.dialogs.InputDialog.on_mount",
    "بروبيفس_ويدجيتس_ديالوجس_ينبوت_ديالوج_عند_مفتاح": "probefs.widgets.dialogs.InputDialog.on_key",
    "بروبيفس_ويدجيتس_ديالوجس_ينبوت_ديالوج_عند_ينبوت_سوبميتيد": "probefs.widgets.dialogs.InputDialog.on_input_submitted",
    "بروبيفس_ويدجيتس_ديالوجس_ينبوت_ديالوج_كومبوس": "probefs.widgets.dialogs.InputDialog.compose",
    "بروبيفس_ويدجيتس_ديريكتوري_قائمة_ديريكتوري_قائمة": "probefs.widgets.directory_list.DirectoryList",
    "بروبيفس_ويدجيتس_ديريكتوري_قائمة_ديريكتوري_قائمة_جلب_هيغليغتيد_ينتري": "probefs.widgets.directory_list.DirectoryList.get_highlighted_entry",
    "بروبيفس_ويدجيتس_ديريكتوري_قائمة_ديريكتوري_قائمة_ريبلي": "probefs.widgets.directory_list.DirectoryList.reapply",
    "بروبيفس_ويدجيتس_ديريكتوري_قائمة_ديريكتوري_قائمة_ضبط_صفّي": "probefs.widgets.directory_list.DirectoryList.set_filter",
    "بروبيفس_ويدجيتس_ديريكتوري_قائمة_ديريكتوري_قائمة_ضبط_ينتريس": "probefs.widgets.directory_list.DirectoryList.set_entries",
    "بروبيفس_ويدجيتس_ديريكتوري_قائمة_ديريكتوري_قائمة_عند_بيانات_تابل_رو_سيليكتيد": "probefs.widgets.directory_list.DirectoryList.on_data_table_row_selected",
    "بروبيفس_ويدجيتس_ديريكتوري_قائمة_ديريكتوري_قائمة_عند_بيانات_تابل_رو_هيغليغتيد": "probefs.widgets.directory_list.DirectoryList.on_data_table_row_highlighted",
    "بروبيفس_ويدجيتس_ديريكتوري_قائمة_ديريكتوري_قائمة_عند_ماونت": "probefs.widgets.directory_list.DirectoryList.on_mount",
    "بروبيفس_ويدجيتس_ديريكتوري_قائمة_ديريكتوري_قائمة_كومبوس": "probefs.widgets.directory_list.DirectoryList.compose",
    "بروبيفس_ويدجيتس_ديريكتوري_قائمة_ديريكتوري_قائمة_موف_كورسور_دون": "probefs.widgets.directory_list.DirectoryList.move_cursor_down",
    "بروبيفس_ويدجيتس_ديريكتوري_قائمة_ديريكتوري_قائمة_موف_كورسور_وب": "probefs.widgets.directory_list.DirectoryList.move_cursor_up",
    "بروبيفس_ويدجيتس_ستاتوس_بار_ستاتوس_بار": "probefs.widgets.status_bar.StatusBar",
    "بروبيفس_ويدجيتس_ستاتوس_بار_ستاتوس_بار_ضبط_صفّي_اكتيف": "probefs.widgets.status_bar.StatusBar.set_filter_active",
    "بروبيفس_ويدجيتس_ستاتوس_بار_ستاتوس_بار_كومبوس": "probefs.widgets.status_bar.StatusBar.compose",
    "بروبيفس_ويدجيتس_ستاتوس_بار_ستاتوس_بار_واتش_رتّب_نمط": "probefs.widgets.status_bar.StatusBar.watch_sort_mode",
    "بروبيفس_ويدجيتس_ستاتوس_بار_ستاتوس_بار_واتش_عنصر_عدد": "probefs.widgets.status_bar.StatusBar.watch_item_count",
    "بروبيفس_ويدجيتس_ستاتوس_بار_ستاتوس_بار_واتش_فري_سباك": "probefs.widgets.status_bar.StatusBar.watch_free_space",
    "بروبيفس_ويدجيتس_ستاتوس_بار_ستاتوس_بار_واتش_مسار": "probefs.widgets.status_bar.StatusBar.watch_path",
    "بروبيفس_ويدجيتس_صفّي_بار_صفّي_بار": "probefs.widgets.filter_bar.FilterBar",
    "بروبيفس_ويدجيتس_صفّي_بار_صفّي_بار_عطّل": "probefs.widgets.filter_bar.FilterBar.deactivate",
    "بروبيفس_ويدجيتس_صفّي_بار_صفّي_بار_عند_مفتاح": "probefs.widgets.filter_bar.FilterBar.on_key",
    "بروبيفس_ويدجيتس_صفّي_بار_صفّي_بار_فعّل": "probefs.widgets.filter_bar.FilterBar.activate",
    "بروبيفس_ويدجيتس_صفّي_بار_صفّي_بار_كومبوس": "probefs.widgets.filter_bar.FilterBar.compose",
    "بروبيفس_ويدجيتس_صفّي_بار_صفّي_بار_واتش_نص": "probefs.widgets.filter_bar.FilterBar.watch__text",
    "بروبيفس_يكونس_أساس_يكون_ضبط": "probefs.icons.base.IconSet",
    "بروبيفس_يكونس_أساس_يكون_ضبط_جلب_كولور": "probefs.icons.base.IconSet.get_color",
    "بروبيفس_يكونس_أساس_يكون_ضبط_جلب_يكون": "probefs.icons.base.IconSet.get_icon",
    "بروبيفس_يكونس_اسي_ضبط_ASCII_يكون_ضبط": "probefs.icons.ascii_set.ASCIIIconSet",
    "بروبيفس_يكونس_اسي_ضبط_ASCII_يكون_ضبط_جلب_كولور": "probefs.icons.ascii_set.ASCIIIconSet.get_color",
    "بروبيفس_يكونس_اسي_ضبط_ASCII_يكون_ضبط_جلب_يكون": "probefs.icons.ascii_set.ASCIIIconSet.get_icon",
    "بروبيفس_يكونس_فاكتوري_حمّل_يكون_ضبط": "probefs.icons.factory.load_icon_set",
    "بروبيفس_يكونس_نيرد_ضبط_نيرد_يكون_ضبط": "probefs.icons.nerd_set.NerdIconSet",
    "بروبيفس_يكونس_نيرد_ضبط_نيرد_يكون_ضبط_جلب_كولور": "probefs.icons.nerd_set.NerdIconSet.get_color",
    "بروبيفس_يكونس_نيرد_ضبط_نيرد_يكون_ضبط_جلب_يكون": "probefs.icons.nerd_set.NerdIconSet.get_icon",
    "بروبيفس_يكونس_يامل_ضبط_YAML_يكون_ضبط": "probefs.icons.yaml_set.YAMLIconSet",
    "بروبيفس_يكونس_يامل_ضبط_YAML_يكون_ضبط_جلب_كولور": "probefs.icons.yaml_set.YAMLIconSet.get_color",
    "بروبيفس_يكونس_يامل_ضبط_YAML_يكون_ضبط_جلب_يكون": "probefs.icons.yaml_set.YAMLIconSet.get_icon",
}

PROBEFS_CONSTS = {
    "بروبيفس_اب_افتراضي_THEME": "probefs.app.DEFAULT_THEME",
    "بروبيفس_اب_بروب_FS_اب_CSS_PATH": "probefs.app.ProbeFSApp.CSS_PATH",
    "بروبيفس_اب_بروب_FS_اب_ينابل_كوماند_باليت": "probefs.app.ProbeFSApp.ENABLE_COMMAND_PALETTE",
    "بروبيفس_سكرينس_سفتب_SFTP_سكرين_افتراضي_CSS": "probefs.screens.sftp.SFTPScreen.DEFAULT_CSS",
    "بروبيفس_فس_بروب_فس_MAX_بريفيو_BYTES": "probefs.fs.probe_fs.MAX_PREVIEW_BYTES",
    "بروبيفس_ويدجيتس_ديالوجس_اباوت_ديالوج_افتراضي_CSS": "probefs.widgets.dialogs.AboutDialog.DEFAULT_CSS",
    "بروبيفس_ويدجيتس_ديالوجس_كونفيرم_ديالوج_افتراضي_CSS": "probefs.widgets.dialogs.ConfirmDialog.DEFAULT_CSS",
    "بروبيفس_ويدجيتس_ديالوجس_كونيكت_ديالوج_افتراضي_CSS": "probefs.widgets.dialogs.ConnectDialog.DEFAULT_CSS",
    "بروبيفس_ويدجيتس_ديالوجس_هيلب_ديالوج_افتراضي_CSS": "probefs.widgets.dialogs.HelpDialog.DEFAULT_CSS",
    "بروبيفس_ويدجيتس_ديالوجس_ينبوت_ديالوج_افتراضي_CSS": "probefs.widgets.dialogs.InputDialog.DEFAULT_CSS",
    "بروبيفس_ويدجيتس_ستاتوس_بار_ستاتوس_بار_افتراضي_CSS": "probefs.widgets.status_bar.StatusBar.DEFAULT_CSS",
    "بروبيفس_ويدجيتس_صفّي_بار_صفّي_بار_افتراضي_CSS": "probefs.widgets.filter_bar.FilterBar.DEFAULT_CSS",
}

IMPORT_MODULES = ['probefs', 'probefs.app', 'probefs.config', 'probefs.core.file_manager', 'probefs.fs.probe_fs', 'probefs.icons.ascii_set', 'probefs.icons.base', 'probefs.icons.factory', 'probefs.icons.nerd_set', 'probefs.icons.yaml_set', 'probefs.rendering.columns', 'probefs.rendering.metadata', 'probefs.screens.main', 'probefs.screens.sftp', 'probefs.theme.builtin', 'probefs.theme.loader', 'probefs.widgets.dialogs', 'probefs.widgets.directory_list', 'probefs.widgets.filter_bar', 'probefs.widgets.preview_pane', 'probefs.widgets.status_bar']
IMPORT_CHECK = r"(?<![\w.])(?:probefs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PROBEFS_HELP = [
    "# probefs - مكتبة probefs للغة APL",
]

_PROBEFS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _probefs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PROBEFS_CONSTS:
        return PROBEFS_CONSTS[word]
    if word in PROBEFS_FUNCS:
        return PROBEFS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PROBEFS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PROBEFS_TOKEN.sub(_probefs_replace, text)
