Last updated: 2026-12-05

# مكتبة uniplot للغة APL

مكتبة uniplot للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `uniplot`.

## التثبيت

```
عمار مكتبة تحميل uniplot
```

أو من داخل مشروعك:

```apl
استورد uniplot
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `uniplot`، فلازم تكون متسطبة:

```
pip install uniplot
```

## الكلمات اللي بتضيفها

**98 عنصراً عربياً** (الدوال: 84، الثوابت: 14).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ونيبلوت_اكسيس_لابيلس_تاريخ_ووقت_لابيل_ضبط_تاريخ_ووقت_لابيل_ضبط` | `uniplot.axis_labels.datetime_label_set.DatetimeLabelSet` | دالة |
| `ونيبلوت_اكسيس_لابيلس_لابيل_ضبط_لابيل_ضبط` | `uniplot.axis_labels.label_set.LabelSet` | دالة |
| `ونيبلوت_اكسيس_لابيلس_لابيل_ضبط_لابيل_ضبط_ريندير` | `uniplot.axis_labels.label_set.LabelSet.render` | دالة |
| `ونيبلوت_اكسيس_لابيلس_لابيل_ضبط_لابيل_ضبط_كومبوت_يف_ريندير_دويس_وفيرلاب` | `uniplot.axis_labels.label_set.LabelSet.compute_if_render_does_overlap` | دالة |
| `ونيبلوت_اكسيس_لابيلس_لابيل_ضبط_لابيل_ضبط_كومبوت_يف_سباسينج_هل_ريجولار` | `uniplot.axis_labels.label_set.LabelSet.compute_if_spacing_is_regular` | دالة |
| `ونيبلوت_بارام_ينيتياليزير_فاليدات_اند_ترانسفورم_خيارات` | `uniplot.param_initializer.validate_and_transform_options` | دالة |
| `ونيبلوت_بلوت_يليمينتس_بريبار_هيستوجرام` | `uniplot.plot_elements.prepare_histogram` | دالة |
| `ونيبلوت_بلوت_يليمينتس_بلوت_تيتل` | `uniplot.plot_elements.plot_title` | دالة |
| `ونيبلوت_بلوت_يليمينتس_عدد_أسطر` | `uniplot.plot_elements.count_lines` | دالة |
| `ونيبلوت_بلوت_يليمينتس_كومبوت_بار_تشارت_هيستوجرام_بوينتس` | `uniplot.plot_elements.compute_bar_chart_histogram_points` | دالة |
| `ونيبلوت_بلوت_يليمينتس_ليجيند` | `uniplot.plot_elements.legend` | دالة |
| `ونيبلوت_بلوت_يليمينتس_يراس_بريفياوس_أسطر` | `uniplot.plot_elements.erase_previous_lines` | دالة |
| `ونيبلوت_بيكسيل_ماتريكس_ريندير` | `uniplot.pixel_matrix.render` | دالة |
| `ونيبلوت_بيكسيل_ماتريكس_ميرج_عند_توب` | `uniplot.pixel_matrix.merge_on_top` | دالة |
| `ونيبلوت_تشاراكتير_سيتس_تشاراكتير_ضبط` | `uniplot.character_sets.CharacterSet` | دالة |
| `ونيبلوت_تشاراكتير_سيتس_تشاراكتير_ضبط_فروم_نص` | `uniplot.character_sets.CharacterSet.from_string` | دالة |
| `ونيبلوت_خيارات_خيارات` | `uniplot.options.Options` | دالة |
| `ونيبلوت_خيارات_خيارات_ريسيت_عرض` | `uniplot.options.Options.reset_view` | دالة |
| `ونيبلوت_خيارات_خيارات_ريسيت_ويدث` | `uniplot.options.Options.reset_width` | دالة |
| `ونيبلوت_خيارات_خيارات_زوم_اوت` | `uniplot.options.Options.zoom_out` | دالة |
| `ونيبلوت_خيارات_خيارات_زوم_ين` | `uniplot.options.Options.zoom_in` | دالة |
| `ونيبلوت_خيارات_خيارات_شيفت_عرض_دون` | `uniplot.options.Options.shift_view_down` | دالة |
| `ونيبلوت_خيارات_خيارات_شيفت_عرض_وب` | `uniplot.options.Options.shift_view_up` | دالة |
| `ونيبلوت_خيارات_خيارات_شيفت_عرض_يسار` | `uniplot.options.Options.shift_view_left` | دالة |
| `ونيبلوت_خيارات_خيارات_شيفت_عرض_يمين` | `uniplot.options.Options.shift_view_right` | دالة |
| `ونيبلوت_داتيتيميس_اكسيس_تيميزون` | `uniplot.datetimes.axis_timezone` | دالة |
| `ونيبلوت_داتيتيميس_تاريخ_ووقت_تيميزون` | `uniplot.datetimes.datetime_timezone` | دالة |
| `ونيبلوت_داتيتيميس_تاريخ_ووقت_ثوانٍ` | `uniplot.datetimes.datetime_seconds` | دالة |
| `ونيبلوت_داتيتيميس_تاريخ_ووقت_سيريس` | `uniplot.datetimes.DatetimeSeries` | دالة |
| `ونيبلوت_داتيتيميس_حشو_تاريخ_ووقت_باوند` | `uniplot.datetimes.pad_datetime_bound` | دالة |
| `ونيبلوت_داتيتيميس_فاليدات_تاريخ_ووقت_خيار` | `uniplot.datetimes.validate_datetime_option` | دالة |
| `ونيبلوت_داتيتيميس_كانونيكال_تيميزون` | `uniplot.datetimes.canonical_timezone` | دالة |
| `ونيبلوت_داتيتيميس_لوكال_إلى_وتك` | `uniplot.datetimes.local_to_utc` | دالة |
| `ونيبلوت_داتيتيميس_نورماليز_تاريخ_ووقت_سيريس` | `uniplot.datetimes.normalize_datetime_series` | دالة |
| `ونيبلوت_داتيتيميس_هل_ميسينج` | `uniplot.datetimes.is_missing` | دالة |
| `ونيبلوت_داتيتيميس_وتك_إلى_لوكال` | `uniplot.datetimes.utc_to_local` | دالة |
| `ونيبلوت_ديسكريتيزير_ديسكريتيز` | `uniplot.discretizer.discretize` | دالة |
| `ونيبلوت_ديسكريتيزير_ديسكريتيز_اري` | `uniplot.discretizer.discretize_array` | دالة |
| `ونيبلوت_ديسكريتيزير_كومبوت_ي_عند_ميدل_من_رو` | `uniplot.discretizer.compute_y_at_middle_of_row` | دالة |
| `ونيبلوت_ديسكريتيزير_ينفيرت_ديسكريتيز` | `uniplot.discretizer.invert_discretize` | دالة |
| `ونيبلوت_ديسكريتيزير_ينفيرت_ديسكريتيز_اري` | `uniplot.discretizer.invert_discretize_array` | دالة |
| `ونيبلوت_سيكتيونس_جينيرات_بودي` | `uniplot.sections.generate_body` | دالة |
| `ونيبلوت_سيكتيونس_جينيرات_بودي_راو_يليمينتس` | `uniplot.sections.generate_body_raw_elements` | دالة |
| `ونيبلوت_سيكتيونس_جينيرات_هيدير` | `uniplot.sections.generate_header` | دالة |
| `ونيبلوت_فيل_ريندير` | `uniplot.fill.render` | دالة |
| `ونيبلوت_فيل_كليب_يكستريم_سيجمينتس` | `uniplot.fill.clip_extreme_segments` | دالة |
| `ونيبلوت_كولورس_كولور` | `uniplot.colors.Color` | دالة |
| `ونيبلوت_كولورس_كولور_فروم_بارام` | `uniplot.colors.Color.from_param` | دالة |
| `ونيبلوت_كولورس_كولور_فروم_تيرمينال` | `uniplot.colors.Color.from_terminal` | دالة |
| `ونيبلوت_كولورس_كولور_فروم_رجب` | `uniplot.colors.Color.from_rgb` | دالة |
| `ونيبلوت_كولورس_كولور_فروم_هيكس` | `uniplot.colors.Color.from_hex` | دالة |
| `ونيبلوت_كولورس_كولور_كولوريز` | `uniplot.colors.Color.colorize` | دالة |
| `ونيبلوت_كولورس_كولور_هل_ينابليد` | `uniplot.colors.Color.is_enabled` | دالة |
| `ونيبلوت_كولورس_كولور_ينابل_نص` | `uniplot.colors.Color.enable_str` | دالة |
| `ونيبلوت_كونفيرسيونس_فلوتيفي` | `uniplot.conversions.floatify` | دالة |
| `ونيبلوت_كونفيرسيونس_كونفيرت_ماتريكس_إلى_روس_من_سوبماتريسيس` | `uniplot.conversions.convert_matrix_to_rows_of_submatrices` | دالة |
| `ونيبلوت_ليجيند_بلاسيمينتس_ليجيند_بلاسيمينت` | `uniplot.legend_placements.LegendPlacement` | دالة |
| `ونيبلوت_ليجيند_بلاسيمينتس_ليجيند_بلاسيمينت_فروم_نص` | `uniplot.legend_placements.LegendPlacement.from_string` | دالة |
| `ونيبلوت_لير_اسيمبلي_اسيمبل_سكاتير_بلوت` | `uniplot.layer_assembly.assemble_scatter_plot` | دالة |
| `ونيبلوت_لير_فاكتوري_برينت_راو_بيكسيل_ماتريكس` | `uniplot.layer_factory.print_raw_pixel_matrix` | دالة |
| `ونيبلوت_لير_فاكتوري_بلانك_تشاراكتير_ماتريكس` | `uniplot.layer_factory.blank_character_matrix` | دالة |
| `ونيبلوت_لير_فاكتوري_ريندير_بوينتس` | `uniplot.layer_factory.render_points` | دالة |
| `ونيبلوت_لير_فاكتوري_ريندير_فيرتيكال_جريدلين` | `uniplot.layer_factory.render_vertical_gridline` | دالة |
| `ونيبلوت_لير_فاكتوري_ريندير_هوريزونتال_جريدلين` | `uniplot.layer_factory.render_horizontal_gridline` | دالة |
| `ونيبلوت_مولتي_سيريس_مولتي_سيريس` | `uniplot.multi_series.MultiSeries` | دالة |
| `ونيبلوت_مولتي_سيريس_مولتي_سيريس_شاب` | `uniplot.multi_series.MultiSeries.shape` | دالة |
| `ونيبلوت_مولتي_سيريس_مولتي_سيريس_ضبط_كس_اكسيس_إلى_سجل_10` | `uniplot.multi_series.MultiSeries.set_x_axis_to_log10` | دالة |
| `ونيبلوت_مولتي_سيريس_مولتي_سيريس_ضبط_ي_اكسيس_إلى_سجل_10` | `uniplot.multi_series.MultiSeries.set_y_axis_to_log10` | دالة |
| `ونيبلوت_مولتي_سيريس_مولتي_سيريس_كس_أدنى` | `uniplot.multi_series.MultiSeries.x_min` | دالة |
| `ونيبلوت_مولتي_سيريس_مولتي_سيريس_كس_أقصى` | `uniplot.multi_series.MultiSeries.x_max` | دالة |
| `ونيبلوت_مولتي_سيريس_مولتي_سيريس_ي_أدنى` | `uniplot.multi_series.MultiSeries.y_min` | دالة |
| `ونيبلوت_مولتي_سيريس_مولتي_سيريس_ي_أقصى` | `uniplot.multi_series.MultiSeries.y_max` | دالة |
| `ونيبلوت_ونيبلوت_بلوت` | `uniplot.uniplot.plot` | دالة |
| `ونيبلوت_ونيبلوت_بلوت_إلى_نص` | `uniplot.uniplot.plot_to_string` | دالة |
| `ونيبلوت_ونيبلوت_بلوت_جين` | `uniplot.uniplot.plot_gen` | دالة |
| `ونيبلوت_ونيبلوت_بلوت_جين_إلى_نص` | `uniplot.uniplot.plot_gen.to_string` | دالة |
| `ونيبلوت_ونيبلوت_بلوت_جين_برينت_سوبسكريبت` | `uniplot.uniplot.plot_gen.print_subscript` | دالة |
| `ونيبلوت_ونيبلوت_بلوت_جين_حدّث` | `uniplot.uniplot.plot_gen.update` | دالة |
| `ونيبلوت_ونيبلوت_بلوت_جين_ريسيت_عرض` | `uniplot.uniplot.plot_gen.reset_view` | دالة |
| `ونيبلوت_ونيبلوت_بلوت_جين_ضبط_بيانات` | `uniplot.uniplot.plot_gen.set_data` | دالة |
| `ونيبلوت_ونيبلوت_سباركلين` | `uniplot.uniplot.sparkline` | دالة |
| `ونيبلوت_ونيبلوت_سباركلين_إلى_نص` | `uniplot.uniplot.sparkline_to_string` | دالة |
| `ونيبلوت_ونيبلوت_هيستوجرام` | `uniplot.uniplot.histogram` | دالة |
| `ونيبلوت_ونيبلوت_هيستوجرام_إلى_نص` | `uniplot.uniplot.histogram_to_string` | دالة |
| `ونيبلوت_اكسيس_لابيلس_تاريخ_ووقت_لابيل_ضبط_LEFT_مارجين_FOR_هوريزونتال_AXIS` | `uniplot.axis_labels.datetime_label_set.LEFT_MARGIN_FOR_HORIZONTAL_AXIS` | ثابت |
| `ونيبلوت_اكسيس_لابيلس_تاريخ_ووقت_لابيلس_LEFT_مارجين_FOR_هوريزونتال_AXIS` | `uniplot.axis_labels.datetime_labels.LEFT_MARGIN_FOR_HORIZONTAL_AXIS` | ثابت |
| `ونيبلوت_اكسيس_لابيلس_تاريخ_ووقت_لابيلس_MAX_SKIP_اماونت` | `uniplot.axis_labels.datetime_labels.MAX_SKIP_AMOUNT` | ثابت |
| `ونيبلوت_اكسيس_لابيلس_لابيل_ضبط_LEFT_مارجين_FOR_هوريزونتال_AXIS` | `uniplot.axis_labels.label_set.LEFT_MARGIN_FOR_HORIZONTAL_AXIS` | ثابت |
| `ونيبلوت_اكسيس_لابيلس_يكستينديد_تالبوت_لابيلس_LEFT_مارجين_FOR_هوريزونتال_AXIS` | `uniplot.axis_labels.extended_talbot_labels.LEFT_MARGIN_FOR_HORIZONTAL_AXIS` | ثابت |
| `ونيبلوت_اكسيس_لابيلس_يكستينديد_تالبوت_لابيلس_MAX_SKIP_اماونت` | `uniplot.axis_labels.extended_talbot_labels.MAX_SKIP_AMOUNT` | ثابت |
| `ونيبلوت_بارام_ينيتياليزير_AUTO_نافذة_ينلارج_عامل` | `uniplot.param_initializer.AUTO_WINDOW_ENLARGE_FACTOR` | ثابت |
| `ونيبلوت_بلوت_يليمينتس_ERASE_LINE` | `uniplot.plot_elements.ERASE_LINE` | ثابت |
| `ونيبلوت_بلوت_يليمينتس_كورسور_UP_ONE` | `uniplot.plot_elements.CURSOR_UP_ONE` | ثابت |
| `ونيبلوت_بلوت_يليمينتس_ليجيند_فيرتيكال_سباسينج` | `uniplot.plot_elements.LEGEND_VERTICAL_SPACING` | ثابت |
| `ونيبلوت_بيكسيل_ماتريكس_BATCH_SIZE` | `uniplot.pixel_matrix.BATCH_SIZE` | ثابت |
| `ونيبلوت_كولورس_COLOR_RESET_CODE` | `uniplot.colors.COLOR_RESET_CODE` | ثابت |
| `ونيبلوت_لير_فاكتوري_COLOR_RESET_CODE` | `uniplot.layer_factory.COLOR_RESET_CODE` | ثابت |
| `ونيبلوت_ونيبلوت_TYPE_تشيكينج` | `uniplot.uniplot.TYPE_CHECKING` | ثابت |
