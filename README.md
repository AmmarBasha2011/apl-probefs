Last updated: 2026-12-08

# مكتبة probefs للغة APL

مكتبة probefs للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `probefs`.

## التثبيت

```
عمار مكتبة تحميل probefs
```

أو من داخل مشروعك:

```apl
استورد probefs
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `probefs`، فلازم تكون متسطبة:

```
pip install probefs
```

## الكلمات اللي بتضيفها

**175 عنصراً عربياً** (الدوال: 163، الثوابت: 12).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بروبيفس_إعداد_إعداد_مسار` | `probefs.config.config_path` | دالة |
| `بروبيفس_إعداد_ثيميس_دير` | `probefs.config.themes_dir` | دالة |
| `بروبيفس_إعداد_حمّل_إعداد` | `probefs.config.load_config` | دالة |
| `بروبيفس_إعداد_حمّل_سفتب_هوستس` | `probefs.config.load_sftp_hosts` | دالة |
| `بروبيفس_إعداد_ساف_سفتب_هوست` | `probefs.config.save_sftp_host` | دالة |
| `بروبيفس_إعداد_سفتب_هوستس_مسار` | `probefs.config.sftp_hosts_path` | دالة |
| `بروبيفس_إعداد_ينيت_إعداد_دير` | `probefs.config.init_config_dir` | دالة |
| `بروبيفس_اب_بروب_FS_اب` | `probefs.app.ProbeFSApp` | دالة |
| `بروبيفس_اب_بروب_FS_اب_عند_ماونت` | `probefs.app.ProbeFSApp.on_mount` | دالة |
| `بروبيفس_اب_مين` | `probefs.app.main` | دالة |
| `بروبيفس_ثيم_بويلتين_حمّل_كل_بويلتين_ثيميس` | `probefs.theme.builtin.load_all_builtin_themes` | دالة |
| `بروبيفس_ثيم_لودير_ثيم_فاليداتيون_خطأ` | `probefs.theme.loader.ThemeValidationError` | دالة |
| `بروبيفس_ثيم_لودير_ثيم_لودير` | `probefs.theme.loader.ThemeLoader` | دالة |
| `بروبيفس_ثيم_لودير_ثيم_لودير_حمّل` | `probefs.theme.loader.ThemeLoader.load` | دالة |
| `بروبيفس_ثيم_لودير_ثيم_لودير_حمّل_فروم_نص` | `probefs.theme.loader.ThemeLoader.load_from_string` | دالة |
| `بروبيفس_رينديرينج_كولومنس_بويلد_رو` | `probefs.rendering.columns.build_row` | دالة |
| `بروبيفس_رينديرينج_ميتاداتا_جلب_كاتيجوري` | `probefs.rendering.metadata.get_category` | دالة |
| `بروبيفس_رينديرينج_ميتاداتا_فورمات_متيم` | `probefs.rendering.metadata.format_mtime` | دالة |
| `بروبيفس_رينديرينج_ميتاداتا_هومان_حجم` | `probefs.rendering.metadata.human_size` | دالة |
| `بروبيفس_رينديرينج_ميتاداتا_ويد_إلى_اسم` | `probefs.rendering.metadata.uid_to_name` | دالة |
| `بروبيفس_سكرينس_سفتب_SFTP_سكرين` | `probefs.screens.sftp.SFTPScreen` | دالة |
| `بروبيفس_سكرينس_سفتب_SFTP_سكرين_اكتيون_ترانسفير` | `probefs.screens.sftp.SFTPScreen.action_transfer` | دالة |
| `بروبيفس_سكرينس_سفتب_SFTP_سكرين_اكتيون_سويتش_بان` | `probefs.screens.sftp.SFTPScreen.action_switch_pane` | دالة |
| `بروبيفس_سكرينس_سفتب_SFTP_سكرين_اكتيون_كورسور_دون` | `probefs.screens.sftp.SFTPScreen.action_cursor_down` | دالة |
| `بروبيفس_سكرينس_سفتب_SFTP_سكرين_اكتيون_كورسور_وب` | `probefs.screens.sftp.SFTPScreen.action_cursor_up` | دالة |
| `بروبيفس_سكرينس_سفتب_SFTP_سكرين_اكتيون_كونيكت` | `probefs.screens.sftp.SFTPScreen.action_connect` | دالة |
| `بروبيفس_سكرينس_سفتب_SFTP_سكرين_اكتيون_ليف` | `probefs.screens.sftp.SFTPScreen.action_leave` | دالة |
| `بروبيفس_سكرينس_سفتب_SFTP_سكرين_اكتيون_ليف_دير` | `probefs.screens.sftp.SFTPScreen.action_leave_dir` | دالة |
| `بروبيفس_سكرينس_سفتب_SFTP_سكرين_اكتيون_ينتير_دير` | `probefs.screens.sftp.SFTPScreen.action_enter_dir` | دالة |
| `بروبيفس_سكرينس_سفتب_SFTP_سكرين_تشيك_اكتيون` | `probefs.screens.sftp.SFTPScreen.check_action` | دالة |
| `بروبيفس_سكرينس_سفتب_SFTP_سكرين_عند_ديريكتوري_قائمة_ينتري_سيليكتيد` | `probefs.screens.sftp.SFTPScreen.on_directory_list_entry_selected` | دالة |
| `بروبيفس_سكرينس_سفتب_SFTP_سكرين_عند_ديريكتوري_قائمة_ينتري_هيغليغتيد` | `probefs.screens.sftp.SFTPScreen.on_directory_list_entry_highlighted` | دالة |
| `بروبيفس_سكرينس_سفتب_SFTP_سكرين_عند_ماونت` | `probefs.screens.sftp.SFTPScreen.on_mount` | دالة |
| `بروبيفس_سكرينس_سفتب_SFTP_سكرين_عند_ونماونت` | `probefs.screens.sftp.SFTPScreen.on_unmount` | دالة |
| `بروبيفس_سكرينس_سفتب_SFTP_سكرين_كومبوس` | `probefs.screens.sftp.SFTPScreen.compose` | دالة |
| `بروبيفس_سكرينس_مين_ديريكتوري_حمّل_فيليد` | `probefs.screens.main.DirectoryLoadFailed` | دالة |
| `بروبيفس_سكرينس_مين_ديريكتوري_لوديد` | `probefs.screens.main.DirectoryLoaded` | دالة |
| `بروبيفس_سكرينس_مين_مين_سكرين` | `probefs.screens.main.MainScreen` | دالة |
| `بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_اباوت` | `probefs.screens.main.MainScreen.action_about` | دالة |
| `بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_احذف` | `probefs.screens.main.MainScreen.action_delete` | دالة |
| `بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_افتح_افتراضي` | `probefs.screens.main.MainScreen.action_open_default` | دالة |
| `بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_انسخ` | `probefs.screens.main.MainScreen.action_copy` | دالة |
| `بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_انسخ_مسار` | `probefs.screens.main.MainScreen.action_copy_path` | دالة |
| `بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_توجل_هيدين` | `probefs.screens.main.MainScreen.action_toggle_hidden` | دالة |
| `بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_جديد_دير` | `probefs.screens.main.MainScreen.action_new_dir` | دالة |
| `بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_جديد_ملف` | `probefs.screens.main.MainScreen.action_new_file` | دالة |
| `بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_جو_باك` | `probefs.screens.main.MainScreen.action_go_back` | دالة |
| `بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_جو_فوروارد` | `probefs.screens.main.MainScreen.action_go_forward` | دالة |
| `بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_جوتو` | `probefs.screens.main.MainScreen.action_goto` | دالة |
| `بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_رتّب` | `probefs.screens.main.MainScreen.action_sort` | دالة |
| `بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_رينام` | `probefs.screens.main.MainScreen.action_rename` | دالة |
| `بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_سفتب` | `probefs.screens.main.MainScreen.action_sftp` | دالة |
| `بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_شيل` | `probefs.screens.main.MainScreen.action_shell` | دالة |
| `بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_صفّي` | `probefs.screens.main.MainScreen.action_filter` | دالة |
| `بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_كورسور_دون` | `probefs.screens.main.MainScreen.action_cursor_down` | دالة |
| `بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_كورسور_وب` | `probefs.screens.main.MainScreen.action_cursor_up` | دالة |
| `بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_ليف_دير` | `probefs.screens.main.MainScreen.action_leave_dir` | دالة |
| `بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_موف` | `probefs.screens.main.MainScreen.action_move` | دالة |
| `بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_هيلب` | `probefs.screens.main.MainScreen.action_help` | دالة |
| `بروبيفس_سكرينس_مين_مين_سكرين_اكتيون_ينتير_دير` | `probefs.screens.main.MainScreen.action_enter_dir` | دالة |
| `بروبيفس_سكرينس_مين_مين_سكرين_تشيك_اكتيون` | `probefs.screens.main.MainScreen.check_action` | دالة |
| `بروبيفس_سكرينس_مين_مين_سكرين_عند_ديريكتوري_حمّل_فيليد` | `probefs.screens.main.MainScreen.on_directory_load_failed` | دالة |
| `بروبيفس_سكرينس_مين_مين_سكرين_عند_ديريكتوري_قائمة_ينتري_سيليكتيد` | `probefs.screens.main.MainScreen.on_directory_list_entry_selected` | دالة |
| `بروبيفس_سكرينس_مين_مين_سكرين_عند_ديريكتوري_قائمة_ينتري_هيغليغتيد` | `probefs.screens.main.MainScreen.on_directory_list_entry_highlighted` | دالة |
| `بروبيفس_سكرينس_مين_مين_سكرين_عند_ديريكتوري_لوديد` | `probefs.screens.main.MainScreen.on_directory_loaded` | دالة |
| `بروبيفس_سكرينس_مين_مين_سكرين_عند_صفّي_بار_صفّي_تشانجيد` | `probefs.screens.main.MainScreen.on_filter_bar_filter_changed` | دالة |
| `بروبيفس_سكرينس_مين_مين_سكرين_عند_صفّي_بار_صفّي_سوبميتيد` | `probefs.screens.main.MainScreen.on_filter_bar_filter_submitted` | دالة |
| `بروبيفس_سكرينس_مين_مين_سكرين_عند_صفّي_بار_صفّي_كليريد` | `probefs.screens.main.MainScreen.on_filter_bar_filter_cleared` | دالة |
| `بروبيفس_سكرينس_مين_مين_سكرين_عند_ماونت` | `probefs.screens.main.MainScreen.on_mount` | دالة |
| `بروبيفس_سكرينس_مين_مين_سكرين_كومبوس` | `probefs.screens.main.MainScreen.compose` | دالة |
| `بروبيفس_فس_بروب_فس_بروب_FS` | `probefs.fs.probe_fs.ProbeFS` | دالة |
| `بروبيفس_فس_بروب_فس_بروب_FS_أغلق` | `probefs.fs.probe_fs.ProbeFS.close` | دالة |
| `بروبيفس_فس_بروب_فس_بروب_FS_افتح_اقرأ` | `probefs.fs.probe_fs.ProbeFS.open_read` | دالة |
| `بروبيفس_فس_بروب_فس_بروب_FS_افتح_اكتب` | `probefs.fs.probe_fs.ProbeFS.open_write` | دالة |
| `بروبيفس_فس_بروب_فس_بروب_FS_افتح_ويث_افتراضي` | `probefs.fs.probe_fs.ProbeFS.open_with_default` | دالة |
| `بروبيفس_فس_بروب_فس_بروب_FS_اقرأ_ارتشيف_ليستينج` | `probefs.fs.probe_fs.ProbeFS.read_archive_listing` | دالة |
| `بروبيفس_فس_بروب_فس_بروب_FS_اقرأ_بدف_نص` | `probefs.fs.probe_fs.ProbeFS.read_pdf_text` | دالة |
| `بروبيفس_فس_بروب_فس_بروب_FS_اقرأ_نص` | `probefs.fs.probe_fs.ProbeFS.read_text` | دالة |
| `بروبيفس_فس_بروب_فس_بروب_FS_انسخ` | `probefs.fs.probe_fs.ProbeFS.copy` | دالة |
| `بروبيفس_فس_بروب_فس_بروب_FS_انسخ_إلى_كليبورد` | `probefs.fs.probe_fs.ProbeFS.copy_to_clipboard` | دالة |
| `بروبيفس_فس_بروب_فس_بروب_FS_تراش` | `probefs.fs.probe_fs.ProbeFS.trash` | دالة |
| `بروبيفس_فس_بروب_فس_بروب_FS_جديد_دير` | `probefs.fs.probe_fs.ProbeFS.new_dir` | دالة |
| `بروبيفس_فس_بروب_فس_بروب_FS_جديد_ملف` | `probefs.fs.probe_fs.ProbeFS.new_file` | دالة |
| `بروبيفس_فس_بروب_فس_بروب_FS_ديسك_وساج` | `probefs.fs.probe_fs.ProbeFS.disk_usage` | دالة |
| `بروبيفس_فس_بروب_فس_بروب_FS_رينام` | `probefs.fs.probe_fs.ProbeFS.rename` | دالة |
| `بروبيفس_فس_بروب_فس_بروب_FS_لس` | `probefs.fs.probe_fs.ProbeFS.ls` | دالة |
| `بروبيفس_فس_بروب_فس_بروب_FS_معلومات` | `probefs.fs.probe_fs.ProbeFS.info` | دالة |
| `بروبيفس_فس_بروب_فس_بروب_FS_موف` | `probefs.fs.probe_fs.ProbeFS.move` | دالة |
| `بروبيفس_فس_بروب_فس_بروب_FS_هوم` | `probefs.fs.probe_fs.ProbeFS.home` | دالة |
| `بروبيفس_فس_بروب_فس_بروب_FS_يسدير` | `probefs.fs.probe_fs.ProbeFS.isdir` | دالة |
| `بروبيفس_فس_بروب_فس_بروب_FS_يكسيستس` | `probefs.fs.probe_fs.ProbeFS.exists` | دالة |
| `بروبيفس_كور_ملف_ماناجير_ملف_ماناجير_كور` | `probefs.core.file_manager.FileManagerCore` | دالة |
| `بروبيفس_كور_ملف_ماناجير_ملف_ماناجير_كور_اسيند` | `probefs.core.file_manager.FileManagerCore.ascend` | دالة |
| `بروبيفس_كور_ملف_ماناجير_ملف_ماناجير_كور_التالي_رتّب_نمط` | `probefs.core.file_manager.FileManagerCore.next_sort_mode` | دالة |
| `بروبيفس_كور_ملف_ماناجير_ملف_ماناجير_كور_جو_باك` | `probefs.core.file_manager.FileManagerCore.go_back` | دالة |
| `بروبيفس_كور_ملف_ماناجير_ملف_ماناجير_كور_جو_فوروارد` | `probefs.core.file_manager.FileManagerCore.go_forward` | دالة |
| `بروبيفس_كور_ملف_ماناجير_ملف_ماناجير_كور_جومب_إلى` | `probefs.core.file_manager.FileManagerCore.jump_to` | دالة |
| `بروبيفس_كور_ملف_ماناجير_ملف_ماناجير_كور_ديسيند` | `probefs.core.file_manager.FileManagerCore.descend` | دالة |
| `بروبيفس_ويدجيتس_بريفيو_بان_بريفيو_بان` | `probefs.widgets.preview_pane.PreviewPane` | دالة |
| `بروبيفس_ويدجيتس_بريفيو_بان_بريفيو_بان_شو_ينتري` | `probefs.widgets.preview_pane.PreviewPane.show_entry` | دالة |
| `بروبيفس_ويدجيتس_بريفيو_بان_بريفيو_بان_كومبوس` | `probefs.widgets.preview_pane.PreviewPane.compose` | دالة |
| `بروبيفس_ويدجيتس_ديالوجس_اباوت_ديالوج` | `probefs.widgets.dialogs.AboutDialog` | دالة |
| `بروبيفس_ويدجيتس_ديالوجس_اباوت_ديالوج_عند_بوتون_بريسيد` | `probefs.widgets.dialogs.AboutDialog.on_button_pressed` | دالة |
| `بروبيفس_ويدجيتس_ديالوجس_اباوت_ديالوج_عند_مفتاح` | `probefs.widgets.dialogs.AboutDialog.on_key` | دالة |
| `بروبيفس_ويدجيتس_ديالوجس_اباوت_ديالوج_كومبوس` | `probefs.widgets.dialogs.AboutDialog.compose` | دالة |
| `بروبيفس_ويدجيتس_ديالوجس_كونفيرم_ديالوج` | `probefs.widgets.dialogs.ConfirmDialog` | دالة |
| `بروبيفس_ويدجيتس_ديالوجس_كونفيرم_ديالوج_عند_بوتون_بريسيد` | `probefs.widgets.dialogs.ConfirmDialog.on_button_pressed` | دالة |
| `بروبيفس_ويدجيتس_ديالوجس_كونفيرم_ديالوج_عند_مفتاح` | `probefs.widgets.dialogs.ConfirmDialog.on_key` | دالة |
| `بروبيفس_ويدجيتس_ديالوجس_كونفيرم_ديالوج_كومبوس` | `probefs.widgets.dialogs.ConfirmDialog.compose` | دالة |
| `بروبيفس_ويدجيتس_ديالوجس_كونيكت_ديالوج` | `probefs.widgets.dialogs.ConnectDialog` | دالة |
| `بروبيفس_ويدجيتس_ديالوجس_كونيكت_ديالوج_عند_بوتون_بريسيد` | `probefs.widgets.dialogs.ConnectDialog.on_button_pressed` | دالة |
| `بروبيفس_ويدجيتس_ديالوجس_كونيكت_ديالوج_عند_سيليكت_تشانجيد` | `probefs.widgets.dialogs.ConnectDialog.on_select_changed` | دالة |
| `بروبيفس_ويدجيتس_ديالوجس_كونيكت_ديالوج_عند_ماونت` | `probefs.widgets.dialogs.ConnectDialog.on_mount` | دالة |
| `بروبيفس_ويدجيتس_ديالوجس_كونيكت_ديالوج_عند_مفتاح` | `probefs.widgets.dialogs.ConnectDialog.on_key` | دالة |
| `بروبيفس_ويدجيتس_ديالوجس_كونيكت_ديالوج_عند_ينبوت_سوبميتيد` | `probefs.widgets.dialogs.ConnectDialog.on_input_submitted` | دالة |
| `بروبيفس_ويدجيتس_ديالوجس_كونيكت_ديالوج_كومبوس` | `probefs.widgets.dialogs.ConnectDialog.compose` | دالة |
| `بروبيفس_ويدجيتس_ديالوجس_هيلب_ديالوج` | `probefs.widgets.dialogs.HelpDialog` | دالة |
| `بروبيفس_ويدجيتس_ديالوجس_هيلب_ديالوج_عند_بوتون_بريسيد` | `probefs.widgets.dialogs.HelpDialog.on_button_pressed` | دالة |
| `بروبيفس_ويدجيتس_ديالوجس_هيلب_ديالوج_عند_مفتاح` | `probefs.widgets.dialogs.HelpDialog.on_key` | دالة |
| `بروبيفس_ويدجيتس_ديالوجس_هيلب_ديالوج_كومبوس` | `probefs.widgets.dialogs.HelpDialog.compose` | دالة |
| `بروبيفس_ويدجيتس_ديالوجس_ينبوت_ديالوج` | `probefs.widgets.dialogs.InputDialog` | دالة |
| `بروبيفس_ويدجيتس_ديالوجس_ينبوت_ديالوج_عند_بوتون_بريسيد` | `probefs.widgets.dialogs.InputDialog.on_button_pressed` | دالة |
| `بروبيفس_ويدجيتس_ديالوجس_ينبوت_ديالوج_عند_ماونت` | `probefs.widgets.dialogs.InputDialog.on_mount` | دالة |
| `بروبيفس_ويدجيتس_ديالوجس_ينبوت_ديالوج_عند_مفتاح` | `probefs.widgets.dialogs.InputDialog.on_key` | دالة |
| `بروبيفس_ويدجيتس_ديالوجس_ينبوت_ديالوج_عند_ينبوت_سوبميتيد` | `probefs.widgets.dialogs.InputDialog.on_input_submitted` | دالة |
| `بروبيفس_ويدجيتس_ديالوجس_ينبوت_ديالوج_كومبوس` | `probefs.widgets.dialogs.InputDialog.compose` | دالة |
| `بروبيفس_ويدجيتس_ديريكتوري_قائمة_ديريكتوري_قائمة` | `probefs.widgets.directory_list.DirectoryList` | دالة |
| `بروبيفس_ويدجيتس_ديريكتوري_قائمة_ديريكتوري_قائمة_جلب_هيغليغتيد_ينتري` | `probefs.widgets.directory_list.DirectoryList.get_highlighted_entry` | دالة |
| `بروبيفس_ويدجيتس_ديريكتوري_قائمة_ديريكتوري_قائمة_ريبلي` | `probefs.widgets.directory_list.DirectoryList.reapply` | دالة |
| `بروبيفس_ويدجيتس_ديريكتوري_قائمة_ديريكتوري_قائمة_ضبط_صفّي` | `probefs.widgets.directory_list.DirectoryList.set_filter` | دالة |
| `بروبيفس_ويدجيتس_ديريكتوري_قائمة_ديريكتوري_قائمة_ضبط_ينتريس` | `probefs.widgets.directory_list.DirectoryList.set_entries` | دالة |
| `بروبيفس_ويدجيتس_ديريكتوري_قائمة_ديريكتوري_قائمة_عند_بيانات_تابل_رو_سيليكتيد` | `probefs.widgets.directory_list.DirectoryList.on_data_table_row_selected` | دالة |
| `بروبيفس_ويدجيتس_ديريكتوري_قائمة_ديريكتوري_قائمة_عند_بيانات_تابل_رو_هيغليغتيد` | `probefs.widgets.directory_list.DirectoryList.on_data_table_row_highlighted` | دالة |
| `بروبيفس_ويدجيتس_ديريكتوري_قائمة_ديريكتوري_قائمة_عند_ماونت` | `probefs.widgets.directory_list.DirectoryList.on_mount` | دالة |
| `بروبيفس_ويدجيتس_ديريكتوري_قائمة_ديريكتوري_قائمة_كومبوس` | `probefs.widgets.directory_list.DirectoryList.compose` | دالة |
| `بروبيفس_ويدجيتس_ديريكتوري_قائمة_ديريكتوري_قائمة_موف_كورسور_دون` | `probefs.widgets.directory_list.DirectoryList.move_cursor_down` | دالة |
| `بروبيفس_ويدجيتس_ديريكتوري_قائمة_ديريكتوري_قائمة_موف_كورسور_وب` | `probefs.widgets.directory_list.DirectoryList.move_cursor_up` | دالة |
| `بروبيفس_ويدجيتس_ستاتوس_بار_ستاتوس_بار` | `probefs.widgets.status_bar.StatusBar` | دالة |
| `بروبيفس_ويدجيتس_ستاتوس_بار_ستاتوس_بار_ضبط_صفّي_اكتيف` | `probefs.widgets.status_bar.StatusBar.set_filter_active` | دالة |
| `بروبيفس_ويدجيتس_ستاتوس_بار_ستاتوس_بار_كومبوس` | `probefs.widgets.status_bar.StatusBar.compose` | دالة |
| `بروبيفس_ويدجيتس_ستاتوس_بار_ستاتوس_بار_واتش_رتّب_نمط` | `probefs.widgets.status_bar.StatusBar.watch_sort_mode` | دالة |
| `بروبيفس_ويدجيتس_ستاتوس_بار_ستاتوس_بار_واتش_عنصر_عدد` | `probefs.widgets.status_bar.StatusBar.watch_item_count` | دالة |
| `بروبيفس_ويدجيتس_ستاتوس_بار_ستاتوس_بار_واتش_فري_سباك` | `probefs.widgets.status_bar.StatusBar.watch_free_space` | دالة |
| `بروبيفس_ويدجيتس_ستاتوس_بار_ستاتوس_بار_واتش_مسار` | `probefs.widgets.status_bar.StatusBar.watch_path` | دالة |
| `بروبيفس_ويدجيتس_صفّي_بار_صفّي_بار` | `probefs.widgets.filter_bar.FilterBar` | دالة |
| `بروبيفس_ويدجيتس_صفّي_بار_صفّي_بار_عطّل` | `probefs.widgets.filter_bar.FilterBar.deactivate` | دالة |
| `بروبيفس_ويدجيتس_صفّي_بار_صفّي_بار_عند_مفتاح` | `probefs.widgets.filter_bar.FilterBar.on_key` | دالة |
| `بروبيفس_ويدجيتس_صفّي_بار_صفّي_بار_فعّل` | `probefs.widgets.filter_bar.FilterBar.activate` | دالة |
| `بروبيفس_ويدجيتس_صفّي_بار_صفّي_بار_كومبوس` | `probefs.widgets.filter_bar.FilterBar.compose` | دالة |
| `بروبيفس_ويدجيتس_صفّي_بار_صفّي_بار_واتش_نص` | `probefs.widgets.filter_bar.FilterBar.watch__text` | دالة |
| `بروبيفس_يكونس_أساس_يكون_ضبط` | `probefs.icons.base.IconSet` | دالة |
| `بروبيفس_يكونس_أساس_يكون_ضبط_جلب_كولور` | `probefs.icons.base.IconSet.get_color` | دالة |
| `بروبيفس_يكونس_أساس_يكون_ضبط_جلب_يكون` | `probefs.icons.base.IconSet.get_icon` | دالة |
| `بروبيفس_يكونس_اسي_ضبط_ASCII_يكون_ضبط` | `probefs.icons.ascii_set.ASCIIIconSet` | دالة |
| `بروبيفس_يكونس_اسي_ضبط_ASCII_يكون_ضبط_جلب_كولور` | `probefs.icons.ascii_set.ASCIIIconSet.get_color` | دالة |
| `بروبيفس_يكونس_اسي_ضبط_ASCII_يكون_ضبط_جلب_يكون` | `probefs.icons.ascii_set.ASCIIIconSet.get_icon` | دالة |
| `بروبيفس_يكونس_فاكتوري_حمّل_يكون_ضبط` | `probefs.icons.factory.load_icon_set` | دالة |
| `بروبيفس_يكونس_نيرد_ضبط_نيرد_يكون_ضبط` | `probefs.icons.nerd_set.NerdIconSet` | دالة |
| `بروبيفس_يكونس_نيرد_ضبط_نيرد_يكون_ضبط_جلب_كولور` | `probefs.icons.nerd_set.NerdIconSet.get_color` | دالة |
| `بروبيفس_يكونس_نيرد_ضبط_نيرد_يكون_ضبط_جلب_يكون` | `probefs.icons.nerd_set.NerdIconSet.get_icon` | دالة |
| `بروبيفس_يكونس_يامل_ضبط_YAML_يكون_ضبط` | `probefs.icons.yaml_set.YAMLIconSet` | دالة |
| `بروبيفس_يكونس_يامل_ضبط_YAML_يكون_ضبط_جلب_كولور` | `probefs.icons.yaml_set.YAMLIconSet.get_color` | دالة |
| `بروبيفس_يكونس_يامل_ضبط_YAML_يكون_ضبط_جلب_يكون` | `probefs.icons.yaml_set.YAMLIconSet.get_icon` | دالة |
| `بروبيفس_اب_افتراضي_THEME` | `probefs.app.DEFAULT_THEME` | ثابت |
| `بروبيفس_اب_بروب_FS_اب_CSS_PATH` | `probefs.app.ProbeFSApp.CSS_PATH` | ثابت |
| `بروبيفس_اب_بروب_FS_اب_ينابل_كوماند_باليت` | `probefs.app.ProbeFSApp.ENABLE_COMMAND_PALETTE` | ثابت |
| `بروبيفس_سكرينس_سفتب_SFTP_سكرين_افتراضي_CSS` | `probefs.screens.sftp.SFTPScreen.DEFAULT_CSS` | ثابت |
| `بروبيفس_فس_بروب_فس_MAX_بريفيو_BYTES` | `probefs.fs.probe_fs.MAX_PREVIEW_BYTES` | ثابت |
| `بروبيفس_ويدجيتس_ديالوجس_اباوت_ديالوج_افتراضي_CSS` | `probefs.widgets.dialogs.AboutDialog.DEFAULT_CSS` | ثابت |
| `بروبيفس_ويدجيتس_ديالوجس_كونفيرم_ديالوج_افتراضي_CSS` | `probefs.widgets.dialogs.ConfirmDialog.DEFAULT_CSS` | ثابت |
| `بروبيفس_ويدجيتس_ديالوجس_كونيكت_ديالوج_افتراضي_CSS` | `probefs.widgets.dialogs.ConnectDialog.DEFAULT_CSS` | ثابت |
| `بروبيفس_ويدجيتس_ديالوجس_هيلب_ديالوج_افتراضي_CSS` | `probefs.widgets.dialogs.HelpDialog.DEFAULT_CSS` | ثابت |
| `بروبيفس_ويدجيتس_ديالوجس_ينبوت_ديالوج_افتراضي_CSS` | `probefs.widgets.dialogs.InputDialog.DEFAULT_CSS` | ثابت |
| `بروبيفس_ويدجيتس_ستاتوس_بار_ستاتوس_بار_افتراضي_CSS` | `probefs.widgets.status_bar.StatusBar.DEFAULT_CSS` | ثابت |
| `بروبيفس_ويدجيتس_صفّي_بار_صفّي_بار_افتراضي_CSS` | `probefs.widgets.filter_bar.FilterBar.DEFAULT_CSS` | ثابت |
