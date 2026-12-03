# AppPatterns
الأنماط الخاصة بتطبيق Flutter اللي مالهاش مقابل مباشر في الويب.

- **Bottom sheet:** بدل الـ `Dialog` و `Drawer` على الموبايل. زوايا 28 فوق، مقبض للسحب، عنوان + سطر توضيح، اختيارات بمساحة لمس كاملة، وزرار أساسي واحد بعرض الشاشة 48dp. الخلفية `scrim`، والسحب لتحت يقفل.
- **Snackbar:** تأكيد بعد إجراء (بدل `Toast`)، فوق الـ bottom nav، لون `ink` معكوس، ومعاه «تراجع» ذهبي لو الإجراء يترجع. 4 ثواني، و `Semantics(liveRegion)`.
- **الدخول بالبصمة / الوش:** بعد أول دخول بكلمة السر + 2FA، المستخدم يقدر يفعّل `local_auth`. الشعار واسم المستخدم، دايرة البصمة `primary-tint`، وبديل «بكلمة السر» دايمًا موجود. الـ tokens في `flutter_secure_storage` بس.
- **إذن الإشعارات:** كارت بيشرح الفايدة قبل ما يطلع طلب النظام، و«مش دلوقتي» من غير ما نسأل تاني لمدة أسبوع. الإشعارات من FCM، والطوارئ بصوت مختلف.
- **من غير إنترنت:** شريط `warning-tint` فوق «بتشوف آخر بيانات من…». القراية من الكاش المحلي، والكتابة (زي إدخال النتايج للمدرب، `QuickEntry`) بتتحفظ وتتبعت لما النت يرجع، زي `OfflineState`.
- **السحب للتحديث:** `RefreshIndicator` بلون `primary` على كارت.

## ربط التوكنز بـ Flutter

- `ThemeData(useMaterial3: true)` بـ `ColorScheme` لكل وضع: `primary` ← primary، `secondary` ← gold، `error` ← flame، `surface` ← surface-card، `onSurface` ← ink، `outline` ← border.
- الألوان اللي مش في Material (success, warning, gold-ink, glass, sidebar, chart-*) في `ThemeExtension<OisColors>` واحد، وكلها جاية من نفس `tokens.json` بسكريبت توليد، ومن غير ألوان مكتوبة في الـ widgets.
- الخط Tajawal (`google_fonts` أو مضمّن)، وأحجام `TextTheme` من نفس سلم الخطوط، والمسافات من `space-*` في `OisSpacing`.
- الزجاج: `BackdropFilter` على الـ bottom nav والـ app bar بس، مع بديل لون ثابت لو الجهاز ضعيف أو «تقليل الحركة/الشفافية» مفعّل.
