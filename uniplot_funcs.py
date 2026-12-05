"""مولّد تلقائياً — مكتبة uniplot لـ APL.

مكتبة uniplot للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية uniplot، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UNIPLOT_FUNCS = {
    "ونيبلوت_اكسيس_لابيلس_تاريخ_ووقت_لابيل_ضبط_تاريخ_ووقت_لابيل_ضبط": "uniplot.axis_labels.datetime_label_set.DatetimeLabelSet",
    "ونيبلوت_اكسيس_لابيلس_لابيل_ضبط_لابيل_ضبط": "uniplot.axis_labels.label_set.LabelSet",
    "ونيبلوت_اكسيس_لابيلس_لابيل_ضبط_لابيل_ضبط_ريندير": "uniplot.axis_labels.label_set.LabelSet.render",
    "ونيبلوت_اكسيس_لابيلس_لابيل_ضبط_لابيل_ضبط_كومبوت_يف_ريندير_دويس_وفيرلاب": "uniplot.axis_labels.label_set.LabelSet.compute_if_render_does_overlap",
    "ونيبلوت_اكسيس_لابيلس_لابيل_ضبط_لابيل_ضبط_كومبوت_يف_سباسينج_هل_ريجولار": "uniplot.axis_labels.label_set.LabelSet.compute_if_spacing_is_regular",
    "ونيبلوت_بارام_ينيتياليزير_فاليدات_اند_ترانسفورم_خيارات": "uniplot.param_initializer.validate_and_transform_options",
    "ونيبلوت_بلوت_يليمينتس_بريبار_هيستوجرام": "uniplot.plot_elements.prepare_histogram",
    "ونيبلوت_بلوت_يليمينتس_بلوت_تيتل": "uniplot.plot_elements.plot_title",
    "ونيبلوت_بلوت_يليمينتس_عدد_أسطر": "uniplot.plot_elements.count_lines",
    "ونيبلوت_بلوت_يليمينتس_كومبوت_بار_تشارت_هيستوجرام_بوينتس": "uniplot.plot_elements.compute_bar_chart_histogram_points",
    "ونيبلوت_بلوت_يليمينتس_ليجيند": "uniplot.plot_elements.legend",
    "ونيبلوت_بلوت_يليمينتس_يراس_بريفياوس_أسطر": "uniplot.plot_elements.erase_previous_lines",
    "ونيبلوت_بيكسيل_ماتريكس_ريندير": "uniplot.pixel_matrix.render",
    "ونيبلوت_بيكسيل_ماتريكس_ميرج_عند_توب": "uniplot.pixel_matrix.merge_on_top",
    "ونيبلوت_تشاراكتير_سيتس_تشاراكتير_ضبط": "uniplot.character_sets.CharacterSet",
    "ونيبلوت_تشاراكتير_سيتس_تشاراكتير_ضبط_فروم_نص": "uniplot.character_sets.CharacterSet.from_string",
    "ونيبلوت_خيارات_خيارات": "uniplot.options.Options",
    "ونيبلوت_خيارات_خيارات_ريسيت_عرض": "uniplot.options.Options.reset_view",
    "ونيبلوت_خيارات_خيارات_ريسيت_ويدث": "uniplot.options.Options.reset_width",
    "ونيبلوت_خيارات_خيارات_زوم_اوت": "uniplot.options.Options.zoom_out",
    "ونيبلوت_خيارات_خيارات_زوم_ين": "uniplot.options.Options.zoom_in",
    "ونيبلوت_خيارات_خيارات_شيفت_عرض_دون": "uniplot.options.Options.shift_view_down",
    "ونيبلوت_خيارات_خيارات_شيفت_عرض_وب": "uniplot.options.Options.shift_view_up",
    "ونيبلوت_خيارات_خيارات_شيفت_عرض_يسار": "uniplot.options.Options.shift_view_left",
    "ونيبلوت_خيارات_خيارات_شيفت_عرض_يمين": "uniplot.options.Options.shift_view_right",
    "ونيبلوت_داتيتيميس_اكسيس_تيميزون": "uniplot.datetimes.axis_timezone",
    "ونيبلوت_داتيتيميس_تاريخ_ووقت_تيميزون": "uniplot.datetimes.datetime_timezone",
    "ونيبلوت_داتيتيميس_تاريخ_ووقت_ثوانٍ": "uniplot.datetimes.datetime_seconds",
    "ونيبلوت_داتيتيميس_تاريخ_ووقت_سيريس": "uniplot.datetimes.DatetimeSeries",
    "ونيبلوت_داتيتيميس_حشو_تاريخ_ووقت_باوند": "uniplot.datetimes.pad_datetime_bound",
    "ونيبلوت_داتيتيميس_فاليدات_تاريخ_ووقت_خيار": "uniplot.datetimes.validate_datetime_option",
    "ونيبلوت_داتيتيميس_كانونيكال_تيميزون": "uniplot.datetimes.canonical_timezone",
    "ونيبلوت_داتيتيميس_لوكال_إلى_وتك": "uniplot.datetimes.local_to_utc",
    "ونيبلوت_داتيتيميس_نورماليز_تاريخ_ووقت_سيريس": "uniplot.datetimes.normalize_datetime_series",
    "ونيبلوت_داتيتيميس_هل_ميسينج": "uniplot.datetimes.is_missing",
    "ونيبلوت_داتيتيميس_وتك_إلى_لوكال": "uniplot.datetimes.utc_to_local",
    "ونيبلوت_ديسكريتيزير_ديسكريتيز": "uniplot.discretizer.discretize",
    "ونيبلوت_ديسكريتيزير_ديسكريتيز_اري": "uniplot.discretizer.discretize_array",
    "ونيبلوت_ديسكريتيزير_كومبوت_ي_عند_ميدل_من_رو": "uniplot.discretizer.compute_y_at_middle_of_row",
    "ونيبلوت_ديسكريتيزير_ينفيرت_ديسكريتيز": "uniplot.discretizer.invert_discretize",
    "ونيبلوت_ديسكريتيزير_ينفيرت_ديسكريتيز_اري": "uniplot.discretizer.invert_discretize_array",
    "ونيبلوت_سيكتيونس_جينيرات_بودي": "uniplot.sections.generate_body",
    "ونيبلوت_سيكتيونس_جينيرات_بودي_راو_يليمينتس": "uniplot.sections.generate_body_raw_elements",
    "ونيبلوت_سيكتيونس_جينيرات_هيدير": "uniplot.sections.generate_header",
    "ونيبلوت_فيل_ريندير": "uniplot.fill.render",
    "ونيبلوت_فيل_كليب_يكستريم_سيجمينتس": "uniplot.fill.clip_extreme_segments",
    "ونيبلوت_كولورس_كولور": "uniplot.colors.Color",
    "ونيبلوت_كولورس_كولور_فروم_بارام": "uniplot.colors.Color.from_param",
    "ونيبلوت_كولورس_كولور_فروم_تيرمينال": "uniplot.colors.Color.from_terminal",
    "ونيبلوت_كولورس_كولور_فروم_رجب": "uniplot.colors.Color.from_rgb",
    "ونيبلوت_كولورس_كولور_فروم_هيكس": "uniplot.colors.Color.from_hex",
    "ونيبلوت_كولورس_كولور_كولوريز": "uniplot.colors.Color.colorize",
    "ونيبلوت_كولورس_كولور_هل_ينابليد": "uniplot.colors.Color.is_enabled",
    "ونيبلوت_كولورس_كولور_ينابل_نص": "uniplot.colors.Color.enable_str",
    "ونيبلوت_كونفيرسيونس_فلوتيفي": "uniplot.conversions.floatify",
    "ونيبلوت_كونفيرسيونس_كونفيرت_ماتريكس_إلى_روس_من_سوبماتريسيس": "uniplot.conversions.convert_matrix_to_rows_of_submatrices",
    "ونيبلوت_ليجيند_بلاسيمينتس_ليجيند_بلاسيمينت": "uniplot.legend_placements.LegendPlacement",
    "ونيبلوت_ليجيند_بلاسيمينتس_ليجيند_بلاسيمينت_فروم_نص": "uniplot.legend_placements.LegendPlacement.from_string",
    "ونيبلوت_لير_اسيمبلي_اسيمبل_سكاتير_بلوت": "uniplot.layer_assembly.assemble_scatter_plot",
    "ونيبلوت_لير_فاكتوري_برينت_راو_بيكسيل_ماتريكس": "uniplot.layer_factory.print_raw_pixel_matrix",
    "ونيبلوت_لير_فاكتوري_بلانك_تشاراكتير_ماتريكس": "uniplot.layer_factory.blank_character_matrix",
    "ونيبلوت_لير_فاكتوري_ريندير_بوينتس": "uniplot.layer_factory.render_points",
    "ونيبلوت_لير_فاكتوري_ريندير_فيرتيكال_جريدلين": "uniplot.layer_factory.render_vertical_gridline",
    "ونيبلوت_لير_فاكتوري_ريندير_هوريزونتال_جريدلين": "uniplot.layer_factory.render_horizontal_gridline",
    "ونيبلوت_مولتي_سيريس_مولتي_سيريس": "uniplot.multi_series.MultiSeries",
    "ونيبلوت_مولتي_سيريس_مولتي_سيريس_شاب": "uniplot.multi_series.MultiSeries.shape",
    "ونيبلوت_مولتي_سيريس_مولتي_سيريس_ضبط_كس_اكسيس_إلى_سجل_10": "uniplot.multi_series.MultiSeries.set_x_axis_to_log10",
    "ونيبلوت_مولتي_سيريس_مولتي_سيريس_ضبط_ي_اكسيس_إلى_سجل_10": "uniplot.multi_series.MultiSeries.set_y_axis_to_log10",
    "ونيبلوت_مولتي_سيريس_مولتي_سيريس_كس_أدنى": "uniplot.multi_series.MultiSeries.x_min",
    "ونيبلوت_مولتي_سيريس_مولتي_سيريس_كس_أقصى": "uniplot.multi_series.MultiSeries.x_max",
    "ونيبلوت_مولتي_سيريس_مولتي_سيريس_ي_أدنى": "uniplot.multi_series.MultiSeries.y_min",
    "ونيبلوت_مولتي_سيريس_مولتي_سيريس_ي_أقصى": "uniplot.multi_series.MultiSeries.y_max",
    "ونيبلوت_ونيبلوت_بلوت": "uniplot.uniplot.plot",
    "ونيبلوت_ونيبلوت_بلوت_إلى_نص": "uniplot.uniplot.plot_to_string",
    "ونيبلوت_ونيبلوت_بلوت_جين": "uniplot.uniplot.plot_gen",
    "ونيبلوت_ونيبلوت_بلوت_جين_إلى_نص": "uniplot.uniplot.plot_gen.to_string",
    "ونيبلوت_ونيبلوت_بلوت_جين_برينت_سوبسكريبت": "uniplot.uniplot.plot_gen.print_subscript",
    "ونيبلوت_ونيبلوت_بلوت_جين_حدّث": "uniplot.uniplot.plot_gen.update",
    "ونيبلوت_ونيبلوت_بلوت_جين_ريسيت_عرض": "uniplot.uniplot.plot_gen.reset_view",
    "ونيبلوت_ونيبلوت_بلوت_جين_ضبط_بيانات": "uniplot.uniplot.plot_gen.set_data",
    "ونيبلوت_ونيبلوت_سباركلين": "uniplot.uniplot.sparkline",
    "ونيبلوت_ونيبلوت_سباركلين_إلى_نص": "uniplot.uniplot.sparkline_to_string",
    "ونيبلوت_ونيبلوت_هيستوجرام": "uniplot.uniplot.histogram",
    "ونيبلوت_ونيبلوت_هيستوجرام_إلى_نص": "uniplot.uniplot.histogram_to_string",
}

UNIPLOT_CONSTS = {
    "ونيبلوت_اكسيس_لابيلس_تاريخ_ووقت_لابيل_ضبط_LEFT_مارجين_FOR_هوريزونتال_AXIS": "uniplot.axis_labels.datetime_label_set.LEFT_MARGIN_FOR_HORIZONTAL_AXIS",
    "ونيبلوت_اكسيس_لابيلس_تاريخ_ووقت_لابيلس_LEFT_مارجين_FOR_هوريزونتال_AXIS": "uniplot.axis_labels.datetime_labels.LEFT_MARGIN_FOR_HORIZONTAL_AXIS",
    "ونيبلوت_اكسيس_لابيلس_تاريخ_ووقت_لابيلس_MAX_SKIP_اماونت": "uniplot.axis_labels.datetime_labels.MAX_SKIP_AMOUNT",
    "ونيبلوت_اكسيس_لابيلس_لابيل_ضبط_LEFT_مارجين_FOR_هوريزونتال_AXIS": "uniplot.axis_labels.label_set.LEFT_MARGIN_FOR_HORIZONTAL_AXIS",
    "ونيبلوت_اكسيس_لابيلس_يكستينديد_تالبوت_لابيلس_LEFT_مارجين_FOR_هوريزونتال_AXIS": "uniplot.axis_labels.extended_talbot_labels.LEFT_MARGIN_FOR_HORIZONTAL_AXIS",
    "ونيبلوت_اكسيس_لابيلس_يكستينديد_تالبوت_لابيلس_MAX_SKIP_اماونت": "uniplot.axis_labels.extended_talbot_labels.MAX_SKIP_AMOUNT",
    "ونيبلوت_بارام_ينيتياليزير_AUTO_نافذة_ينلارج_عامل": "uniplot.param_initializer.AUTO_WINDOW_ENLARGE_FACTOR",
    "ونيبلوت_بلوت_يليمينتس_ERASE_LINE": "uniplot.plot_elements.ERASE_LINE",
    "ونيبلوت_بلوت_يليمينتس_كورسور_UP_ONE": "uniplot.plot_elements.CURSOR_UP_ONE",
    "ونيبلوت_بلوت_يليمينتس_ليجيند_فيرتيكال_سباسينج": "uniplot.plot_elements.LEGEND_VERTICAL_SPACING",
    "ونيبلوت_بيكسيل_ماتريكس_BATCH_SIZE": "uniplot.pixel_matrix.BATCH_SIZE",
    "ونيبلوت_كولورس_COLOR_RESET_CODE": "uniplot.colors.COLOR_RESET_CODE",
    "ونيبلوت_لير_فاكتوري_COLOR_RESET_CODE": "uniplot.layer_factory.COLOR_RESET_CODE",
    "ونيبلوت_ونيبلوت_TYPE_تشيكينج": "uniplot.uniplot.TYPE_CHECKING",
}

IMPORT_MODULES = ['uniplot', 'uniplot.axis_labels.datetime_label_set', 'uniplot.axis_labels.datetime_labels', 'uniplot.axis_labels.extended_talbot_labels', 'uniplot.axis_labels.label_set', 'uniplot.character_sets', 'uniplot.colors', 'uniplot.conversions', 'uniplot.datetimes', 'uniplot.discretizer', 'uniplot.fill', 'uniplot.layer_assembly', 'uniplot.layer_factory', 'uniplot.legend_placements', 'uniplot.multi_series', 'uniplot.options', 'uniplot.param_initializer', 'uniplot.pixel_matrix', 'uniplot.plot_elements', 'uniplot.sections', 'uniplot.uniplot']
IMPORT_CHECK = r"(?<![\w.])(?:uniplot)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UNIPLOT_HELP = [
    "# uniplot - مكتبة uniplot للغة APL",
]

_UNIPLOT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _uniplot_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UNIPLOT_CONSTS:
        return UNIPLOT_CONSTS[word]
    if word in UNIPLOT_FUNCS:
        return UNIPLOT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UNIPLOT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UNIPLOT_TOKEN.sub(_uniplot_replace, text)
