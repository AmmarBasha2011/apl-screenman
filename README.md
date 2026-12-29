Last updated: 2026-12-08

# مكتبة screenman للغة APL

مكتبة screenman للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `screenman`.

## التثبيت

```
عمار مكتبة تحميل screenman
```

أو من داخل مشروعك:

```apl
استورد screenman
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `screenman`، فلازم تكون متسطبة:

```
pip install screenman
```

## الكلمات اللي بتضيفها

**29 عنصراً عربياً** (الدوال: 29، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سكرينمان_إعداد_إعداد` | `screenman.config.Config` | دالة |
| `سكرينمان_إعداد_إعداد_حمّل_فروم_تومل` | `screenman.config.Config.load_from_toml` | دالة |
| `سكرينمان_سكرين_إنشاء_سكرين` | `screenman.screen.create_screen` | دالة |
| `سكرينمان_سكرين_ابلي_لياوت` | `screenman.screen.apply_layout` | دالة |
| `سكرينمان_سكرين_ابلي_ميرور` | `screenman.screen.apply_mirror` | دالة |
| `سكرينمان_سكرين_بارس_سكرين_كونيكتيون` | `screenman.screen.parse_screen_connection` | دالة |
| `سكرينمان_سكرين_بارس_سكرين_موديس` | `screenman.screen.parse_screen_modes` | دالة |
| `سكرينمان_سكرين_بارس_كسراندر` | `screenman.screen.parse_xrandr` | دالة |
| `سكرينمان_سكرين_بارس_يديد_بيانات` | `screenman.screen.parse_edid_data` | دالة |
| `سكرينمان_سكرين_جد_ينتيرنال_يكستيرنال` | `screenman.screen.find_internal_external` | دالة |
| `سكرينمان_سكرين_ديتيرمين_لياوت` | `screenman.screen.determine_layout` | دالة |
| `سكرينمان_سكرين_سكرين` | `screenman.screen.Screen` | دالة |
| `سكرينمان_سكرين_سكرين_افيلابل_ريسولوتيونس` | `screenman.screen.Screen.available_resolutions` | دالة |
| `سكرينمان_سكرين_سكرين_بويلد_كمد` | `screenman.screen.Screen.build_cmd` | دالة |
| `سكرينمان_سكرين_سكرين_تشيك_ريسولوتيون` | `screenman.screen.Screen.check_resolution` | دالة |
| `سكرينمان_سكرين_كونيكتيد_سكرينس` | `screenman.screen.connected_screens` | دالة |
| `سكرينمان_سكرين_نمط` | `screenman.screen.Mode` | دالة |
| `سكرينمان_سكرين_نمط_ريسولوتيون` | `screenman.screen.Mode.resolution` | دالة |
| `سكرينمان_سكرين_نمط_كمد_نص` | `screenman.screen.Mode.cmd_str` | دالة |
| `سكرينمان_كلي_كونفيجور_لوجير` | `screenman.cli.configure_logger` | دالة |
| `سكرينمان_وتيلس_دوّر_ديريكتيون` | `screenman.utils.RotateDirection` | دالة |
| `سكرينمان_وتيلس_روت_إلى_نص` | `screenman.utils.rot_to_str` | دالة |
| `سكرينمان_وتيلس_ريسكان_بسي` | `screenman.utils.rescan_pci` | دالة |
| `سكرينمان_وتيلس_سكرين_سيتينجس` | `screenman.utils.ScreenSettings` | دالة |
| `سكرينمان_وتيلس_نص_إلى_روت` | `screenman.utils.str_to_rot` | دالة |
| `سكرينمان_وتيلس_يكسيك_كمد` | `screenman.utils.exec_cmd` | دالة |
| `سكرينمان_يديد_يديد` | `screenman.edid.Edid` | دالة |
| `سكرينمان_يديد_يديد_جلب_فالباك_ويد` | `screenman.edid.Edid.get_fallback_uid` | دالة |
| `سكرينمان_يديد_يديد_فروم_يديد_هيكس` | `screenman.edid.Edid.from_edid_hex` | دالة |
