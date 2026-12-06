import json
import streamlit as st
import streamlit.components.v1 as components
import pandas as pd

# MUST be the first Streamlit command executed
st.set_page_config(page_title="Piano Theory Visualizer", page_icon="🎹", layout="wide")

# --- Custom Minimalist Piano Icon ---
PIANO_ICON = (
    '<svg width="36" height="36" viewBox="0 0 100 100" fill="currentColor" '
    'xmlns="http://www.w3.org/2000/svg" style="vertical-align: -9px; margin-right: 8px;">'
    '<rect x="10" y="20" width="80" height="60" rx="5" fill="none" stroke="currentColor" stroke-width="4"/>'
    '<line x1="26" y1="20" x2="26" y2="80" stroke="currentColor" stroke-width="3"/>'
    '<line x1="42" y1="20" x2="42" y2="80" stroke="currentColor" stroke-width="3"/>'
    '<line x1="58" y1="20" x2="58" y2="80" stroke="currentColor" stroke-width="3"/>'
    '<line x1="74" y1="20" x2="74" y2="80" stroke="currentColor" stroke-width="3"/>'
    '<rect x="18" y="20" width="12" height="35" rx="1.5" fill="currentColor"/>'
    '<rect x="34" y="20" width="12" height="35" rx="1.5" fill="currentColor"/>'
    '<rect x="66" y="20" width="12" height="35" rx="1.5" fill="currentColor"/>'
    '</svg>'
)

# --- Translation Dictionary ---
TEXTS = {
    'en': {
        'app_title': "Piano Music Theory & Chord Visualizer",
        'about': "About This App",
        'about_desc': (
            "Welcome to the **Piano Music Theory & Chord Visualizer**!\n\n"
            "Explore scales and modes with proper diatonic spelling, view chords on a real "
            "piano keyboard, audition voicings with built-in Web Audio playback, and experiment "
            "with inversions and smooth voice leading."
        ),
        'created_by': "**Refactored & Enhanced by:** AI (Gemini)",
        'co_created_by': "**Original framework by:** Mark Cui",
        'powered_by': (
            "**Powered by:**\n"
            "- 🐍 Python (Music Theory & SVG Engine)\n"
            "- 🐼 Pandas (Chord Reference Tables)\n"
            "- 🔊 Web Audio API (Built-in Synth)\n"
            "- 🎈 Streamlit (Interactive UI)"
        ),
        'notation_label': "Note Notation",
        'notation_letter': "Letter Names (C, D, E)",
        'notation_solfege': "Fixed-Do Solfège (Do, Ré, Mi)",
        'display_mode': "Display Mode:",
        'notes_letter': "Notes (C, E, G)",
        'notes_solfege': "Notes (Do, Mi, Sol)",
        'intervals': "Intervals (1, 3, 5)",
        'choose_root': "Root Note / Key:",
        'choose_scale': "Scale / Mode Type:",
        'show_sevenths': "Show 7th Chords",
        'prac_seventh': "Practical 7th (Replace Major vii° with V7)",
        'prac_seventh_help': "Applies to the Major (Ionian) scale only.",
        'inversion_explorer': "Enable Inversion Explorer",
        'inversion_help': "Explore Root Position, 1st, 2nd, and (for 7th chords) 3rd Inversion voicings with slash notation.",
        'smooth_voicing': "Smooth Voice Leading",
        'smooth_voicing_help': "Automatically chooses chord inversions that minimize hand movement across the progression.",
        'pentatonic_note': "Diatonic chord progressions, 7th chords, and inversions apply to 7-note scales/modes.",
        'inversion_expander': "Explore Inversions for {0}",
        'highlight_degree': "Highlight Chord Degree on Full Keyboard:",
        'highlight_none': "None (Full Scale Only)",
        'results_for': "Results for",
        'highlighting_degree': "Highlighting Degree",
        'practical': "Practical",
        'scale_notes': "Scale Notes:",
        'octave_range': "Full Keyboard Octaves:",
        'start_octave': "Starting Octave:",
        'full_keyboard': "1. Full Keyboard Map",
        'diatonic_chords': "2. Diatonic Chords & Progressions",
        'progression': "Select Progression:",
        'prog_all': "All 7 Diatonic Chords",
        'prog_pop': "Pop / Modern",
        'prog_rock': "Classic Rock",
        'prog_jazz': "Jazz / R&B",
        'prog_sad': "Emotional / Ballad",
        'degree': "Degree",
        'play_scale': "▶ Play Scale",
        'play_chord': "▶ Play Chord",
        'play_prog': "▶ Play Progression",
        'play_inv': "▶ Play",
        'table_degree': "Degree",
        'table_roman': "Roman",
        'table_chord': "Chord",
        'table_voicing': "Voicing",
        'table_notes': "Notes",
        'legend_key_root': "Key Root",
        'legend_chord_root': "Chord Root",
        'legend_chord_tone': "Chord Tone",
        'legend_scale_note': "Other Scale Note",
        'interval_clarification_title': "💡 Key vs. Chord Root Interval Clarification",
        'interval_clarification_body': (
            "**{title}**\n\n"
            "• **Full Keyboard Map:** Intervals are measured from the **Key Root ({key})** "
            "(e.g., Lydian uses `#4`; Harmonic Minor uses `b3`, `b6`, `7`).\n"
            "• **Chord Voicings & Inversions:** Intervals are measured from each **Chord's Root** "
            "(e.g., diminished 7th uses `1, b3, b5, bb7`; augmented uses `1, 3, #5`)."
        ),
        'inversions': {
            'Root Position': 'Root Position',
            '1st Inversion': '1st Inversion',
            '2nd Inversion': '2nd Inversion',
            '3rd Inversion': '3rd Inversion',
        },
        'scale_types': {
            'Major': 'Major (Ionian)',
            'Natural Minor': 'Natural Minor (Aeolian)',
            'Harmonic Minor': 'Harmonic Minor',
            'Melodic Minor': 'Melodic Minor',
            'Dorian': 'Dorian Mode',
            'Phrygian': 'Phrygian Mode',
            'Lydian': 'Lydian Mode',
            'Mixolydian': 'Mixolydian Mode',
            'Locrian': 'Locrian Mode',
            'Major Pentatonic': 'Major Pentatonic',
            'Minor Pentatonic': 'Minor Pentatonic',
        },
    },
    'zh': {
        'app_title': "钢琴乐理与和弦可视化工具",
        'about': "关于本应用",
        'about_desc': (
            "欢迎使用**钢琴乐理与和弦可视化工具**！\n\n"
            "本工具采用严格的顺阶音名拼写规则，提供真实的钢琴键盘视图、内置网页音频试听、"
            "和弦转位斜杠标记以及平滑声部连接（Voice Leading）功能。"
        ),
        'created_by': "**重构与增强：** AI (Gemini)",
        'co_created_by': "**原框架作者：** Mark Cui",
        'powered_by': (
            "**技术支持：**\n"
            "- 🐍 Python (乐理引擎与 SVG 键盘)\n"
            "- 🐼 Pandas (和弦总览表格)\n"
            "- 🔊 Web Audio API (内置合成器试听)\n"
            "- 🎈 Streamlit (交互界面)"
        ),
        'notation_label': "音名记谱法",
        'notation_letter': "字母音名 (C, D, E)",
        'notation_solfege': "固定调唱名 (Do, Ré, Mi)",
        'display_mode': "显示模式：",
        'notes_letter': "音名 (C, E, G)",
        'notes_solfege': "唱名 (Do, Mi, Sol)",
        'intervals': "音程 / 级数 (1, 3, 5)",
        'choose_root': "选择根音 / 调性：",
        'choose_scale': "选择音阶 / 调式：",
        'show_sevenths': "显示七和弦",
        'prac_seventh': "实用七级 (大调中将 vii° 替换为 V7)",
        'prac_seventh_help': "仅适用于自然大调 (Ionian)。",
        'inversion_explorer': "启用和弦转位探索",
        'inversion_help': "在键盘上查看原位、第一转位、第二转位及七和弦的第三转位（含斜杠和弦标记）。",
        'smooth_voicing': "平滑声部连接 (Voice Leading)",
        'smooth_voicing_help': "自动为进行中的每个和弦选择手部移动距离最小的转位。",
        'pentatonic_note': "顺阶和弦进行、七和弦与转位功能适用于七声音阶/调式。",
        'inversion_expander': "探索 {0} 的所有转位",
        'highlight_degree': "在完整键盘上高亮显示和弦级数：",
        'highlight_none': "无（仅显示完整音阶）",
        'results_for': "分析结果：",
        'highlighting_degree': "当前高亮级数",
        'practical': "实用替换",
        'scale_notes': "音阶包含音：",
        'octave_range': "完整键盘八度数：",
        'start_octave': "起始八度：",
        'full_keyboard': "1. 完整钢琴键盘分布图",
        'diatonic_chords': "2. 顺阶和弦与常见进行",
        'progression': "选择和弦进行：",
        'prog_all': "全部 7 个顺阶和弦",
        'prog_pop': "流行乐",
        'prog_rock': "经典摇滚",
        'prog_jazz': "爵士 / R&B",
        'prog_sad': "抒情 / 慢歌",
        'degree': "级数",
        'play_scale': "▶ 试听音阶",
        'play_chord': "▶ 试听和弦",
        'play_prog': "▶ 试听整段进行",
        'play_inv': "▶ 试听",
        'table_degree': "级数",
        'table_roman': "罗马数字",
        'table_chord': "和弦名称",
        'table_voicing': "声部/转位",
        'table_notes': "组成音",
        'legend_key_root': "调性根音",
        'legend_chord_root': "和弦根音",
        'legend_chord_tone': "和弦构成音",
        'legend_scale_note': "音阶其他音",
        'interval_clarification_title': "💡 调性根音 vs 和弦根音音程说明",
        'interval_clarification_body': (
            "**{title}**\n\n"
            "• **完整键盘分布图：** 音程相对于**调性根音 ({key})** 精确计算"
            "（例如利底亚调式显示 `#4`，和声小调显示 `b3, b6, 7`）。\n"
            "• **和弦指法与转位：** 音程相对于**该和弦自身的根音**精确计算"
            "（例如减七和弦显示 `1, b3, b5, bb7`，增三和弦显示 `1, 3, #5`）。"
        ),
        'inversions': {
            'Root Position': '原位 (Root)',
            '1st Inversion': '第一转位 (1st Inv)',
            '2nd Inversion': '第二转位 (2nd Inv)',
            '3rd Inversion': '第三转位 (3rd Inv)',
        },
        'scale_types': {
            'Major': '大调 (Major / Ionian)',
            'Natural Minor': '自然小调 (Natural Minor / Aeolian)',
            'Harmonic Minor': '和声小调 (Harmonic Minor)',
            'Melodic Minor': '旋律小调 (Melodic Minor)',
            'Dorian': '多利亚调式 (Dorian)',
            'Phrygian': '弗里吉亚调式 (Phrygian)',
            'Lydian': '利底亚调式 (Lydian)',
            'Mixolydian': '混合利底亚调式 (Mixolydian)',
            'Locrian': '洛克里亚调式 (Locrian)',
            'Major Pentatonic': '大调五声音阶 (Major Pentatonic)',
            'Minor Pentatonic': '小调五声音阶 (Minor Pentatonic)',
        },
    },
    'fr': {
        'app_title': "Visualiseur de Théorie Musicale et Piano",
        'about': "À Propos de cette Application",
        'about_desc': (
            "Bienvenue dans le **Visualiseur de Théorie Musicale pour Piano** !\n\n"
            "Explorez les gammes et modes avec une orthographe diatonique rigoureuse, "
            "visualisez les accords sur un vrai clavier de piano, écoutez-les via Web Audio "
            "et testez les renversements ainsi que la conduite des voix."
        ),
        'created_by': "**Refondu & Amélioré par :** IA (Gemini)",
        'co_created_by': "**Cadre original par :** Mark Cui",
        'powered_by': (
            "**Propulsé par :**\n"
            "- 🐍 Python (Théorie Musicale & Clavier SVG)\n"
            "- 🐼 Pandas (Tableaux d'Accords)\n"
            "- 🔊 Web Audio API (Synthétiseur Intégré)\n"
            "- 🎈 Streamlit (Interface Interactive)"
        ),
        'notation_label': "Notation des Notes",
        'notation_letter': "Anglo-saxonne (C, D, E)",
        'notation_solfege': "Solfège (Do, Ré, Mi)",
        'display_mode': "Mode d'affichage :",
        'notes_letter': "Notes (C, E, G)",
        'notes_solfege': "Notes (Do, Mi, Sol)",
        'intervals': "Intervalles (1, 3, 5)",
        'choose_root': "Fondamentale / Tonalité :",
        'choose_scale': "Type de Gamme / Mode :",
        'show_sevenths': "Afficher les Accords de 7ème",
        'prac_seventh': "7ème Pratique (Remplace vii° Majeur par V7)",
        'prac_seventh_help': "S'applique uniquement à la gamme Majeure (Ionien).",
        'inversion_explorer': "Activer l'Explorateur de Renversements",
        'inversion_help': "Explorez l'état fondamental, le 1er, le 2ème et (pour les 7èmes) le 3ème renversement.",
        'smooth_voicing': "Conduite des Voix Fluide",
        'smooth_voicing_help': "Choisit automatiquement les renversements minimisant les déplacements de la main.",
        'pentatonic_note': "Les progressions diatoniques, accords de 7ème et renversements s'appliquent aux gammes à 7 notes.",
        'inversion_expander': "Explorer les Renversements pour {0}",
        'highlight_degree': "Mettre en évidence un Degré sur le Clavier Complet :",
        'highlight_none': "Aucun (Gamme Complète Uniquement)",
        'results_for': "Résultats pour",
        'highlighting_degree': "Degré Mis en Évidence",
        'practical': "Pratique",
        'scale_notes': "Notes de la Gamme :",
        'octave_range': "Octaves du Clavier Complet :",
        'start_octave': "Octave de Départ :",
        'full_keyboard': "1. Carte Complète du Clavier",
        'diatonic_chords': "2. Accords Diatoniques et Progressions",
        'progression': "Sélectionnez une Progression :",
        'prog_all': "Les 7 Accords Diatoniques",
        'prog_pop': "Pop / Moderne",
        'prog_rock': "Rock Classique",
        'prog_jazz': "Jazz / R&B",
        'prog_sad': "Ballade / Émotionnel",
        'degree': "Degré",
        'play_scale': "▶ Écouter la Gamme",
        'play_chord': "▶ Écouter l'Accord",
        'play_prog': "▶ Écouter la Progression",
        'play_inv': "▶ Écouter",
        'table_degree': "Degré",
        'table_roman': "Chiffrage",
        'table_chord': "Accord",
        'table_voicing': "Position",
        'table_notes': "Notes",
        'legend_key_root': "Tonique",
        'legend_chord_root': "Fondamentale",
        'legend_chord_tone': "Note d'Accord",
        'legend_scale_note': "Autre Note de Gamme",
        'interval_clarification_title': "💡 Précision sur les Intervalles",
        'interval_clarification_body': (
            "**{title}**\n\n"
            "• **Carte Complète du Clavier :** Les intervalles sont calculés par rapport à la **Tonique ({key})** "
            "(ex. : Lydien utilise `#4` ; Mineur Harmonique utilise `b3, b6, 7`).\n"
            "• **Voicings et Renversements :** Les intervalles sont calculés par rapport à la **Fondamentale de chaque accord** "
            "(ex. : 7ème diminuée = `1, b3, b5, bb7` ; augmenté = `1, 3, #5`)."
        ),
        'inversions': {
            'Root Position': 'État Fondamental',
            '1st Inversion': '1er Renversement',
            '2nd Inversion': '2ème Renversement',
            '3rd Inversion': '3ème Renversement',
        },
        'scale_types': {
            'Major': 'Majeure (Ionien)',
            'Natural Minor': 'Mineure Naturelle (Éolien)',
            'Harmonic Minor': 'Mineure Harmonique',
            'Melodic Minor': 'Mineure Mélodique',
            'Dorian': 'Mode Dorien',
            'Phrygian': 'Mode Phrygien',
            'Lydian': 'Mode Lydien',
            'Mixolydian': 'Mode Mixolydien',
            'Locrian': 'Mode Locrien',
            'Major Pentatonic': 'Pentatonique Majeure',
            'Minor Pentatonic': 'Pentatonique Mineure',
        },
    },
}

# --- 1. Music Theory Engine ---

BASE_LETTERS = ['C', 'D', 'E', 'F', 'G', 'A', 'B']
LETTER_TO_SEMITONE = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
MAJOR_DEGREE_SEMITONES = [0, 2, 4, 5, 7, 9, 11]
SOLFEGE_MAP = {'C': 'Do', 'D': 'Ré', 'E': 'Mi', 'F': 'Fa', 'G': 'Sol', 'A': 'La', 'B': 'Si'}

# Includes standard sharp minor roots (G#, D#) alongside enharmonic flat roots
ALL_KEYS = ['C', 'G', 'D', 'A', 'E', 'B', 'F#', 'Gb', 'C#', 'Db', 'G#', 'Ab', 'D#', 'Eb', 'Bb', 'F']

SCALE_INTERVALS = {
    'Major': [0, 2, 4, 5, 7, 9, 11],
    'Natural Minor': [0, 2, 3, 5, 7, 8, 10],
    'Harmonic Minor': [0, 2, 3, 5, 7, 8, 11],
    'Melodic Minor': [0, 2, 3, 5, 7, 9, 11],
    'Dorian': [0, 2, 3, 5, 7, 9, 10],
    'Phrygian': [0, 1, 3, 5, 7, 8, 10],
    'Lydian': [0, 2, 4, 6, 7, 9, 11],
    'Mixolydian': [0, 2, 4, 5, 7, 9, 10],
    'Locrian': [0, 1, 3, 5, 6, 8, 10],
    'Major Pentatonic': [0, 2, 4, 7, 9],
    'Minor Pentatonic': [0, 3, 5, 7, 10],
}

# Roman numerals with accidentals relative to the parallel Major scale
ROMAN_NUMERALS_TRIAD = {
    'Major':          ["I", "ii", "iii", "IV", "V", "vi", "vii°"],
    'Natural Minor':  ["i", "ii°", "bIII", "iv", "v", "bVI", "bVII"],
    'Harmonic Minor': ["i", "ii°", "bIII+", "iv", "V", "bVI", "vii°"],
    'Melodic Minor':  ["i", "ii", "bIII+", "IV", "V", "vi°", "vii°"],
    'Dorian':         ["i", "ii", "bIII", "IV", "v", "vi°", "bVII"],
    'Phrygian':       ["i", "bII", "bIII", "iv", "v°", "bVI", "bvii"],
    'Lydian':         ["I", "II", "iii", "#iv°", "V", "vi", "vii"],
    'Mixolydian':     ["I", "ii", "iii°", "IV", "v", "vi", "bVII"],
    'Locrian':        ["i°", "bII", "biii", "iv", "bV", "bVI", "bvii"],
}

ROMAN_NUMERALS_7TH = {
    'Major':          ["Imaj7", "ii7", "iii7", "IVmaj7", "V7", "vi7", "viiø7"],
    'Natural Minor':  ["i7", "iiø7", "bIIImaj7", "iv7", "v7", "bVImaj7", "bVII7"],
    'Harmonic Minor': ["i(maj7)", "iiø7", "bIIImaj7#5", "iv7", "V7", "bVImaj7", "vii°7"],
    'Melodic Minor':  ["i(maj7)", "ii7", "bIIImaj7#5", "IV7", "V7", "viø7", "viiø7"],
    'Dorian':         ["i7", "ii7", "bIIImaj7", "IV7", "v7", "viø7", "bVIImaj7"],
    'Phrygian':       ["i7", "bIImaj7", "bIII7", "iv7", "vø7", "bVImaj7", "bvii7"],
    'Lydian':         ["Imaj7", "II7", "iii7", "#ivø7", "Vmaj7", "vi7", "vii7"],
    'Mixolydian':     ["I7", "ii7", "iiiø7", "IVmaj7", "v7", "vi7", "bVIImaj7"],
    'Locrian':        ["iø7", "bIImaj7", "biii7", "iv7", "bVmaj7", "bVI7", "bvii7"],
}

FALLBACK_INTERVALS = {
    0: '1', 1: 'b2', 2: '2', 3: 'b3', 4: '3', 5: '4',
    6: 'b5', 7: '5', 8: 'b6', 9: '6', 10: 'b7', 11: '7',
}


def get_pitch(note_str: str) -> int:
    if not note_str:
        return -1
    val = LETTER_TO_SEMITONE.get(note_str[0], 0)
    for acc in note_str[1:]:
        if acc == '#':
            val += 1
        elif acc == 'x':
            val += 2
        elif acc == 'b':
            val -= 1
    return val % 12


def format_note(note_str: str, notation: str = 'letter') -> str:
    """Format a spelled note in either letter notation (C#) or Fixed-Do Solfège (Do#)."""
    if not note_str:
        return ""
    if notation == 'solfege':
        return SOLFEGE_MAP.get(note_str[0], note_str[0]) + note_str[1:]
    return note_str


def spell_pitch_for_letter(target_pitch: int, expected_letter: str) -> str:
    """Spell a pitch class (0-11) using a specific diatonic letter name."""
    diff = (target_pitch - LETTER_TO_SEMITONE[expected_letter]) % 12
    accidental_map = {0: '', 1: '#', 2: 'x', 11: 'b', 10: 'bb'}
    if diff in accidental_map:
        return expected_letter + accidental_map[diff]
    chromatic = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
    return chromatic[target_pitch % 12]


def get_exact_interval(ref_note: str, target_note: str) -> str:
    """Compute exact diatonic interval (e.g., #4, #5, bb7) using letter + semitone distance."""
    semis = (get_pitch(target_note) - get_pitch(ref_note)) % 12
    deg = (BASE_LETTERS.index(target_note[0]) - BASE_LETTERS.index(ref_note[0])) % 7
    diff = ((semis - MAJOR_DEGREE_SEMITONES[deg] + 6) % 12) - 6
    acc_map = {-2: 'bb', -1: 'b', 0: '', 1: '#', 2: 'x'}
    if diff in acc_map:
        return f"{acc_map[diff]}{deg + 1}"
    return FALLBACK_INTERVALS[semis]


def get_scale(root_note: str, scale_type: str) -> list[str]:
    """Return a properly diatonically spelled scale (including pentatonics)."""
    if scale_type == 'Major Pentatonic':
        parent = get_scale(root_note, 'Major')
        return [parent[i] for i in (0, 1, 2, 4, 5)]
    if scale_type == 'Minor Pentatonic':
        parent = get_scale(root_note, 'Natural Minor')
        return [parent[i] for i in (0, 2, 3, 4, 6)]

    root_pitch = get_pitch(root_note)
    start_letter_idx = BASE_LETTERS.index(root_note[0])
    intervals = SCALE_INTERVALS[scale_type]
    spelled = []
    for i, semi in enumerate(intervals):
        expected_letter = BASE_LETTERS[(start_letter_idx + i) % 7]
        spelled.append(spell_pitch_for_letter((root_pitch + semi) % 12, expected_letter))
    return spelled


def get_chord_from_scale(scale: list[str], degree: int, include_seventh: bool = False) -> list[str]:
    n = len(scale)
    root_idx = (degree - 1) % n
    chord = [
        scale[root_idx],
        scale[(root_idx + 2) % n],
        scale[(root_idx + 4) % n],
    ]
    if include_seventh:
        chord.append(scale[(root_idx + 6) % n])
    return chord


def get_chord_name(chord_notes: list[str], notation: str = 'letter', bass_note: str | None = None) -> str:
    root_pitch = get_pitch(chord_notes[0])
    third_dist = (get_pitch(chord_notes[1]) - root_pitch) % 12
    fifth_dist = (get_pitch(chord_notes[2]) - root_pitch) % 12
    root_label = format_note(chord_notes[0], notation)

    quality = ""
    if len(chord_notes) == 4:
        seventh_dist = (get_pitch(chord_notes[3]) - root_pitch) % 12
        seventh_map = {
            (4, 7, 11): "maj7",
            (4, 7, 10): "7",
            (3, 7, 11): "m(maj7)",
            (3, 7, 10): "m7",
            (3, 6, 10): "m7b5",
            (3, 6, 9):  "dim7",
            (4, 8, 11): "maj7#5",
            (4, 8, 10): "aug7",
        }
        quality = seventh_map.get((third_dist, fifth_dist, seventh_dist), "")
    else:
        triad_map = {
            (4, 7): "Major",
            (3, 7): "minor",
            (3, 6): "dim",
            (4, 8): "aug",
        }
        quality = triad_map.get((third_dist, fifth_dist), "")

    base_name = f"{root_label} {quality}".strip()
    if bass_note and bass_note != chord_notes[0]:
        return f"{base_name} / {format_note(bass_note, notation)}"
    return base_name


def get_inversions(chord_notes: list[str]) -> dict[str, list[str]]:
    invs = {
        'Root Position': chord_notes,
        '1st Inversion': chord_notes[1:] + chord_notes[:1],
        '2nd Inversion': chord_notes[2:] + chord_notes[:2],
    }
    if len(chord_notes) == 4:
        invs['3rd Inversion'] = chord_notes[3:] + chord_notes[:3]
    return invs


def voicing_to_midi(voicing_notes: list[str], start_octave: int = 3) -> list[int]:
    """Convert an ascending ordered list of note names into absolute MIDI numbers (C4 = 60)."""
    midis = []
    current_oct = start_octave
    last_pitch = -1
    for note in voicing_notes:
        p = get_pitch(note)
        if p <= last_pitch:
            current_oct += 1
        midis.append((current_oct + 1) * 12 + p)
        last_pitch = p
    return midis


def scale_to_midi(scale_notes: list[str], start_octave: int = 4) -> list[int]:
    """Convert scale notes to ascending MIDI pitches including the top octave root."""
    midis = voicing_to_midi(scale_notes, start_octave=start_octave)
    midis.append(midis[0] + 12)
    return midis


def compute_smooth_progression_voicings(
    chord_list: list[list[str]],
    min_midi: int = 48,   # C3
    max_midi: int = 71,   # B4
    center_midi: int = 60,  # Middle C (C4)
) -> list[tuple[str, list[str], list[int]]]:
    """
    Pick an inversion & octave placement inside [min_midi, max_midi] for each chord
    that minimizes total voice movement from the previous chord.
    Returns list of (inversion_key, ordered_notes, midi_pitches).
    """
    results: list[tuple[str, list[str], list[int]]] = []
    prev_midis: list[int] | None = None

    for chord_notes in chord_list:
        invs = get_inversions(chord_notes)
        candidates = []
        for inv_key, inv_notes in invs.items():
            for start_oct in (3, 4):
                midis = voicing_to_midi(inv_notes, start_octave=start_oct)
                if midis[0] >= min_midi and midis[-1] <= max_midi:
                    candidates.append((inv_key, inv_notes, midis))

        if not candidates:
            fallback_midis = voicing_to_midi(chord_notes, start_octave=3)
            results.append(('Root Position', chord_notes, fallback_midis))
            prev_midis = fallback_midis
            continue

        if prev_midis is None:
            root_cands = [c for c in candidates if c[0] == 'Root Position']
            pool = root_cands if root_cands else candidates
            best = min(
                pool,
                key=lambda c: abs((sum(c[2]) / len(c[2])) - center_midi),
            )
        else:
            def cost(cand):
                midis = cand[2]
                if len(midis) == len(prev_midis):
                    movement = sum(abs(a - b) for a, b in zip(midis, prev_midis))
                else:
                    movement = sum(min(abs(a - b) for b in prev_midis) for a in midis)
                centroid_drift = abs((sum(midis) / len(midis)) - center_midi) * 0.25
                return movement + centroid_drift

            best = min(candidates, key=cost)

        results.append(best)
        prev_midis = best[2]

    return results


# --- 2. SVG Piano Keyboard Renderer ---

WHITE_PITCH_CLASSES = {0, 2, 4, 5, 7, 9, 11}
BLACK_KEY_OFFSETS = {
    1: 0.65,   # C# / Db
    3: 1.72,   # D# / Eb
    6: 3.63,   # F# / Gb
    8: 4.68,   # G# / Ab
    10: 5.73,  # A# / Bb
}

ROLE_COLORS = {
    'key_root':   ('#10b981', '#059669', '#ffffff'),  # Emerald
    'chord_root': ('#f59e0b', '#d97706', '#ffffff'),  # Amber
    'chord_tone': ('#2563eb', '#1d4ed8', '#ffffff'),  # Royal Blue
    'scale_note': ('#8b5cf6', '#7c3aed', '#ffffff'),  # Soft Violet
}


def render_piano_svg(
    start_octave: int,
    num_octaves: int,
    highlights: dict[int, tuple[str, str]],
    max_width_px: int = 920,
) -> str:
    """
    Build a clean, responsive horizontal SVG piano keyboard.
    highlights maps absolute MIDI note -> (role_key, label_text).
    role_key is one of: 'key_root', 'chord_root', 'chord_tone', 'scale_note'.
    """
    white_w = 42
    white_h = 156
    black_w = 27
    black_h = 96
    total_whites = num_octaves * 7
    svg_w = total_whites * white_w + 2
    svg_h = white_h + 4

    white_els = []
    black_els = []

    white_idx = 0
    for oct_num in range(start_octave, start_octave + num_octaves):
        oct_start_white_idx = white_idx
        for pc in range(12):
            midi = (oct_num + 1) * 12 + pc
            if pc in WHITE_PITCH_CLASSES:
                x = white_idx * white_w + 1
                if midi in highlights:
                    role, label = highlights[midi]
                    fill, stroke, text_color = ROLE_COLORS[role]
                    key_fill = fill
                    key_stroke = stroke
                else:
                    key_fill = "#ffffff"
                    key_stroke = "#94a3b8"
                    label = ""
                    text_color = "#1e293b"

                white_els.append(
                    f'<rect x="{x}" y="1" width="{white_w}" height="{white_h}" rx="4" '
                    f'fill="{key_fill}" stroke="{key_stroke}" stroke-width="1.4"/>'
                )

                if pc == 0:
                    oct_label_color = "rgba(255,255,255,0.85)" if midi in highlights else "#94a3b8"
                    white_els.append(
                        f'<text x="{x + white_w / 2:.1f}" y="{white_h - 8}" text-anchor="middle" '
                        f'font-family="system-ui, -apple-system, sans-serif" font-size="10" '
                        f'font-weight="600" fill="{oct_label_color}">C{oct_num}</text>'
                    )

                if label:
                    font_size = 13 if len(label) <= 3 else 11
                    label_y = white_h - 28 if pc == 0 else white_h - 18
                    white_els.append(
                        f'<text x="{x + white_w / 2:.1f}" y="{label_y}" text-anchor="middle" '
                        f'font-family="system-ui, -apple-system, sans-serif" font-size="{font_size}" '
                        f'font-weight="700" fill="{text_color}">{label}</text>'
                    )
                white_idx += 1

        for pc, rel_offset in BLACK_KEY_OFFSETS.items():
            midi = (oct_num + 1) * 12 + pc
            x = (oct_start_white_idx + rel_offset) * white_w + 1
            if midi in highlights:
                role, label = highlights[midi]
                fill, stroke, text_color = ROLE_COLORS[role]
                key_fill = fill
                key_stroke = stroke
            else:
                key_fill = "#1e293b"
                key_stroke = "#0f172a"
                label = ""
                text_color = "#ffffff"

            black_els.append(
                f'<rect x="{x:.1f}" y="1" width="{black_w}" height="{black_h}" rx="3" '
                f'fill="{key_fill}" stroke="{key_stroke}" stroke-width="1.2"/>'
            )
            if label:
                font_size = 10.5 if len(label) <= 3 else 9
                black_els.append(
                    f'<text x="{x + black_w / 2:.1f}" y="{black_h - 12}" text-anchor="middle" '
                    f'font-family="system-ui, -apple-system, sans-serif" font-size="{font_size}" '
                    f'font-weight="700" fill="{text_color}">{label}</text>'
                )

    svg = (
        f'<div style="width: 100%; max-width: {max_width_px}px; margin: 4px 0 10px 0;">'
        f'<svg viewBox="0 0 {svg_w} {svg_h}" width="100%" xmlns="http://www.w3.org/2000/svg" '
        f'style="display: block; filter: drop-shadow(0 2px 4px rgba(0,0,0,0.08));">'
        + "".join(white_els)
        + "".join(black_els)
        + "</svg></div>"
    )
    return svg


def render_legend_html(items: list[tuple[str, str]]) -> str:
    chips = []
    for role, text in items:
        bg = ROLE_COLORS[role][0]
        chips.append(
            f'<span style="display:inline-flex; align-items:center; gap:6px; margin-right:16px; '
            f'font-size:0.86rem; font-weight:500;">'
            f'<span style="width:12px; height:12px; border-radius:3px; background:{bg}; display:inline-block;"></span>'
            f'{text}</span>'
        )
    return f'<div style="margin: 2px 0 8px 0; display:flex; flex-wrap:wrap; align-items:center;">{"".join(chips)}</div>'


# --- 3. Web Audio Synthesizer Component ---

def render_audio_button(
    button_label: str,
    midi_sequence: list[list[int]],
    step_sec: float = 0.65,
    note_dur: float = 1.2,
    btn_color: str = "#2563eb",
    compact: bool = False,
) -> None:
    """
    Render a lightweight inline HTML/JS Web Audio synth button.
    midi_sequence is a list of chords (each chord is a list of MIDI note numbers).
    """
    seq_json = json.dumps(midi_sequence)
    pad = "5px 12px" if compact else "7px 16px"
    font_size = "13px" if compact else "14px"
    height = 38 if compact else 44

    html = f"""
    <div style="margin:0; padding:0; display:flex; align-items:center;">
      <button id="playBtn" style="
        background: {btn_color};
        color: #ffffff;
        border: none;
        border-radius: 8px;
        padding: {pad};
        font-size: {font_size};
        font-weight: 600;
        font-family: system-ui, -apple-system, sans-serif;
        cursor: pointer;
        box-shadow: 0 1px 3px rgba(0,0,0,0.18);
        transition: opacity 0.15s ease, transform 0.08s ease;
      " onmousedown="this.style.transform='scale(0.97)'" onmouseup="this.style.transform='scale(1)'">
        {button_label}
      </button>
    </div>
    <script>
      let audioCtx = null;
      const sequence = {seq_json};
      const stepSec = {step_sec};
      const noteDur = {note_dur};

      function midiToFreq(m) {{
        return 440 * Math.pow(2, (m - 69) / 12);
      }}

      function playPianoTone(ctx, freq, startTime, duration, voiceCount) {{
        const gainNode = ctx.createGain();
        const filter = ctx.createBiquadFilter();
        filter.type = 'lowpass';
        filter.frequency.setValueAtTime(Math.min(freq * 6, 4800), startTime);
        filter.frequency.exponentialRampToValueAtTime(Math.max(freq * 1.5, 450), startTime + duration);

        const osc1 = ctx.createOscillator();
        const osc2 = ctx.createOscillator();
        const subGain = ctx.createGain();
        osc1.type = 'triangle';
        osc2.type = 'sine';
        osc1.frequency.setValueAtTime(freq, startTime);
        osc2.frequency.setValueAtTime(freq * 2, startTime);
        subGain.gain.setValueAtTime(0.22, startTime);

        const peak = 0.28 / Math.sqrt(Math.max(voiceCount, 1));
        gainNode.gain.setValueAtTime(0.0001, startTime);
        gainNode.gain.linearRampToValueAtTime(peak, startTime + 0.015);
        gainNode.gain.exponentialRampToValueAtTime(peak * 0.45, startTime + 0.25);
        gainNode.gain.exponentialRampToValueAtTime(0.0001, startTime + duration);

        osc1.connect(filter);
        osc2.connect(subGain);
        subGain.connect(filter);
        filter.connect(gainNode);
        gainNode.connect(ctx.destination);

        osc1.start(startTime);
        osc2.start(startTime);
        osc1.stop(startTime + duration + 0.05);
        osc2.stop(startTime + duration + 0.05);
      }}

      document.getElementById('playBtn').addEventListener('click', () => {{
        const AudioContext = window.AudioContext || window.webkitAudioContext;
        if (!audioCtx) audioCtx = new AudioContext();
        if (audioCtx.state === 'suspended') audioCtx.resume();

        const now = audioCtx.currentTime + 0.03;
        sequence.forEach((chord, idx) => {{
          const t = now + idx * stepSec;
          chord.forEach((midi, nIdx) => {{
            playPianoTone(audioCtx, midiToFreq(midi), t + nIdx * 0.018, noteDur, chord.length);
          }});
        }});
      }});
    </script>
    """
    components.html(html, height=height)


def render_dataframe_responsive(df: pd.DataFrame) -> None:
    """Render DataFrame cleanly across both older and newer Streamlit versions."""
    ver_parts = [int(p) for p in st.__version__.split(".")[:2] if p.isdigit()]
    if len(ver_parts) >= 2 and (ver_parts[0], ver_parts[1]) >= (1, 50):
        st.dataframe(df, width="stretch", hide_index=True)
    else:
        st.dataframe(df, use_container_width=True, hide_index=True)


# --- 4. User Interface ---

lang_choice = st.sidebar.selectbox("Language / 语言 / Langue", ["English", "中文", "Français"])
lang = {'English': 'en', '中文': 'zh', 'Français': 'fr'}[lang_choice]
t = TEXTS[lang]

default_notation_idx = 1 if lang == 'fr' else 0
notation_choice = st.sidebar.radio(
    t['notation_label'],
    ['letter', 'solfege'],
    index=default_notation_idx,
    format_func=lambda x: t['notation_letter'] if x == 'letter' else t['notation_solfege'],
)

with st.sidebar:
    st.markdown("---")
    st.markdown(f"## {PIANO_ICON} {t['about']}", unsafe_allow_html=True)
    st.markdown(t['about_desc'])
    st.markdown("---")
    st.markdown(t['created_by'])
    st.markdown(t['co_created_by'])
    st.write("")
    st.markdown(t['powered_by'])

st.markdown(f"# {PIANO_ICON} {t['app_title']}", unsafe_allow_html=True)

sel_col1, sel_col2 = st.columns(2)
with sel_col1:
    selected_root = st.selectbox(
        t['choose_root'],
        ALL_KEYS,
        format_func=lambda k: format_note(k, notation_choice),
    )
with sel_col2:
    selected_scale_type = st.selectbox(
        t['choose_scale'],
        list(SCALE_INTERVALS.keys()),
        format_func=lambda x: t['scale_types'][x],
    )

is_seven_note = len(SCALE_INTERVALS[selected_scale_type]) == 7
is_major = selected_scale_type == 'Major'

st.markdown("---")

notes_mode_label = t['notes_solfege'] if notation_choice == 'solfege' else t['notes_letter']
display_mode = st.radio(
    t['display_mode'],
    ["Notes", "Intervals"],
    format_func=lambda x: notes_mode_label if x == "Notes" else t['intervals'],
    horizontal=True,
)

if display_mode == "Intervals":
    st.info(
        t['interval_clarification_body'].format(
            title=t['interval_clarification_title'],
            key=format_note(selected_root, notation_choice),
        )
    )

opt_col1, opt_col2, opt_col3, opt_col4 = st.columns(4)
with opt_col1:
    show_sevenths = st.checkbox(
        t['show_sevenths'],
        value=False,
        disabled=not is_seven_note,
    )
with opt_col2:
    use_practical_seventh = st.checkbox(
        t['prac_seventh'],
        value=False,
        disabled=not is_major,
        help=t['prac_seventh_help'],
    )
with opt_col3:
    enable_inversions = st.checkbox(
        t['inversion_explorer'],
        value=False,
        disabled=not is_seven_note,
        help=t['inversion_help'],
    )
with opt_col4:
    use_smooth_voicing = st.checkbox(
        t['smooth_voicing'],
        value=False,
        disabled=not is_seven_note,
        help=t['smooth_voicing_help'],
    )

# Normalize disabled flags
show_sevenths = show_sevenths and is_seven_note
use_practical_seventh = use_practical_seventh and is_major
enable_inversions = enable_inversions and is_seven_note
use_smooth_voicing = use_smooth_voicing and is_seven_note

scale = get_scale(selected_root, selected_scale_type)

if is_seven_note:
    roman_numerals = list(
        (ROMAN_NUMERALS_7TH if show_sevenths else ROMAN_NUMERALS_TRIAD)[selected_scale_type]
    )
    if use_practical_seventh:
        roman_numerals[6] = f"V7 ({t['practical']})"
else:
    roman_numerals = []

# --- SECTION 1: Full Keyboard Map ---
st.markdown("---")
st.subheader(t['full_keyboard'])

kb_ctrl1, kb_ctrl2, kb_ctrl3 = st.columns([2, 1, 1])
with kb_ctrl1:
    if is_seven_note:
        degree_options = [0, 1, 2, 3, 4, 5, 6, 7]
        chord_degree = st.selectbox(
            t['highlight_degree'],
            degree_options,
            index=1,
            format_func=lambda d: (
                t['highlight_none'] if d == 0 else f"{t['degree']} {d} ({roman_numerals[d - 1]})"
            ),
        )
    else:
        chord_degree = 0
with kb_ctrl2:
    num_octaves = st.slider(t['octave_range'], min_value=1, max_value=4, value=2)
with kb_ctrl3:
    start_octave = st.selectbox(t['start_octave'], [2, 3, 4], index=1, format_func=lambda o: f"C{o}")

active_chord_notes: list[str] = []
active_chord_name = ""
if is_seven_note and chord_degree > 0:
    if chord_degree == 7 and use_practical_seventh:
        active_chord_notes = get_chord_from_scale(scale, 5, include_seventh=True)
        active_chord_name = f"{get_chord_name(active_chord_notes, notation_choice)} ({t['practical']} V7)"
    else:
        active_chord_notes = get_chord_from_scale(scale, chord_degree, include_seventh=show_sevenths)
        active_chord_name = get_chord_name(active_chord_notes, notation_choice)

header_root = format_note(selected_root, notation_choice)
if active_chord_name:
    st.markdown(
        f"**{t['results_for']} {header_root} {t['scale_types'][selected_scale_type]}** "
        f"— {t['highlighting_degree']} {chord_degree}: **{active_chord_name}**"
    )
else:
    st.markdown(f"**{t['results_for']} {header_root} {t['scale_types'][selected_scale_type]}**")

formatted_scale = "  •  ".join(format_note(n, notation_choice) for n in scale)
st.write(f"**{t['scale_notes']}** {formatted_scale}")

aud_col1, aud_col2, _ = st.columns([1, 1, 3])
with aud_col1:
    scale_midis = [[m] for m in scale_to_midi(scale, start_octave=max(start_octave, 4))]
    render_audio_button(t['play_scale'], scale_midis, step_sec=0.32, note_dur=0.55, btn_color="#059669")
with aud_col2:
    if active_chord_notes:
        chord_midis = [voicing_to_midi(active_chord_notes, start_octave=start_octave)]
        render_audio_button(t['play_chord'], chord_midis, step_sec=0.6, note_dur=1.4, btn_color="#2563eb")

# Full keyboard shows all scale notes + highlights active chord tones on top
scale_pitch_to_note = {get_pitch(n): n for n in scale}
chord_pitch_set = {get_pitch(n) for n in active_chord_notes}
key_root_pitch = get_pitch(selected_root)
chord_root_pitch = get_pitch(active_chord_notes[0]) if active_chord_notes else -1

full_kb_highlights: dict[int, tuple[str, str]] = {}
for oct_num in range(start_octave, start_octave + num_octaves):
    for pc, spelled in scale_pitch_to_note.items():
        midi = (oct_num + 1) * 12 + pc
        label = (
            get_exact_interval(selected_root, spelled)
            if display_mode == "Intervals"
            else format_note(spelled, notation_choice)
        )
        if pc == key_root_pitch:
            role = 'key_root'
        elif pc == chord_root_pitch:
            role = 'chord_root'
        elif pc in chord_pitch_set:
            role = 'chord_tone'
        else:
            role = 'scale_note'
        full_kb_highlights[midi] = (role, label)

legend_items = [('key_root', t['legend_key_root'])]
if active_chord_notes and chord_root_pitch != key_root_pitch:
    legend_items.append(('chord_root', t['legend_chord_root']))
if active_chord_notes:
    legend_items.append(('chord_tone', t['legend_chord_tone']))
legend_items.append(('scale_note', t['legend_scale_note']))

st.markdown(render_legend_html(legend_items), unsafe_allow_html=True)
st.markdown(
    render_piano_svg(
        start_octave=start_octave,
        num_octaves=num_octaves,
        highlights=full_kb_highlights,
        max_width_px=min(480 * num_octaves, 1180),
    ),
    unsafe_allow_html=True,
)

# --- SECTION 2: Diatonic Chords & Progressions ---
if not is_seven_note:
    st.info(t['pentatonic_note'])
else:
    st.markdown("---")
    st.subheader(t['diatonic_chords'])

    def prog_label(base_key: str, degs: list[int]) -> str:
        rn_str = " – ".join(roman_numerals[d - 1] for d in degs)
        return f"{t[base_key]} ({rn_str})"

    prog_definitions = [
        ('all',  [1, 2, 3, 4, 5, 6, 7], f"{t['prog_all']} ({roman_numerals[0]} – {roman_numerals[6]})"),
        ('pop',  [1, 5, 6, 4],          prog_label('prog_pop', [1, 5, 6, 4])),
        ('rock', [1, 4, 5],             prog_label('prog_rock', [1, 4, 5])),
        ('jazz', [2, 5, 1],             prog_label('prog_jazz', [2, 5, 1])),
        ('sad',  [6, 4, 1, 5],          prog_label('prog_sad', [6, 4, 1, 5])),
    ]
    prog_keys = [p[0] for p in prog_definitions]
    prog_map = {p[0]: (p[1], p[2]) for p in prog_definitions}

    selected_prog_key = st.selectbox(
        t['progression'],
        prog_keys,
        format_func=lambda k: prog_map[k][1],
    )
    degrees_to_show = prog_map[selected_prog_key][0]

    prog_chords: list[tuple[int, str, list[str]]] = []
    for deg in degrees_to_show:
        if deg == 7 and use_practical_seventh:
            c_notes = get_chord_from_scale(scale, 5, include_seventh=True)
        else:
            c_notes = get_chord_from_scale(scale, deg, include_seventh=show_sevenths)
        prog_chords.append((deg, roman_numerals[deg - 1], c_notes))

    if use_smooth_voicing:
        voicings = compute_smooth_progression_voicings([c[2] for c in prog_chords])
    else:
        voicings = [
            ('Root Position', c[2], voicing_to_midi(c[2], start_octave=3))
            for c in prog_chords
        ]

    render_audio_button(
        t['play_prog'],
        [v[2] for v in voicings],
        step_sec=0.85,
        note_dur=1.15,
        btn_color="#7c3aed",
    )

    summary_rows = []
    for (deg, roman, root_notes), (inv_key, voiced_notes, _) in zip(prog_chords, voicings):
        c_name = get_chord_name(root_notes, notation_choice, bass_note=voiced_notes[0])
        summary_rows.append({
            t['table_degree']: deg,
            t['table_roman']: roman,
            t['table_chord']: c_name,
            t['table_voicing']: t['inversions'][inv_key],
            t['table_notes']: " – ".join(format_note(n, notation_choice) for n in voiced_notes),
        })
    render_dataframe_responsive(pd.DataFrame(summary_rows))

    st.markdown(
        render_legend_html([
            ('key_root', t['legend_chord_root']),
            ('chord_tone', t['legend_chord_tone']),
        ]),
        unsafe_allow_html=True,
    )

    def build_voicing_highlights(
        root_chord_notes: list[str],
        voiced_notes: list[str],
        midis: list[int],
    ) -> dict[int, tuple[str, str]]:
        chord_root = root_chord_notes[0]
        hl = {}
        for note, m in zip(voiced_notes, midis):
            label = (
                get_exact_interval(chord_root, note)
                if display_mode == "Intervals"
                else format_note(note, notation_choice)
            )
            role = 'key_root' if note == chord_root else 'chord_tone'
            hl[m] = (role, label)
        return hl

    for (deg, roman, root_notes), (inv_key, voiced_notes, voiced_midis) in zip(prog_chords, voicings):
        chord_display_name = get_chord_name(root_notes, notation_choice, bass_note=voiced_notes[0])
        base_chord_name = get_chord_name(root_notes, notation_choice)
        formatted_voiced = "  •  ".join(format_note(n, notation_choice) for n in voiced_notes)
        formatted_intervals = "  •  ".join(get_exact_interval(root_notes[0], n) for n in voiced_notes)

        hdr_col, play_col = st.columns([4, 1])
        with hdr_col:
            st.markdown(f"### {t['degree']} {deg} ({roman}) — **{chord_display_name}**")
            st.caption(
                f"{t['inversions'][inv_key]}  |  {formatted_voiced}  ({formatted_intervals})"
            )
        with play_col:
            render_audio_button(
                t['play_chord'],
                [voiced_midis],
                step_sec=0.5,
                note_dur=1.35,
                btn_color="#2563eb",
                compact=True,
            )

        st.markdown(
            render_piano_svg(
                start_octave=3,
                num_octaves=2,
                highlights=build_voicing_highlights(root_notes, voiced_notes, voiced_midis),
                max_width_px=760,
            ),
            unsafe_allow_html=True,
        )

        if enable_inversions:
            with st.expander(t['inversion_expander'].format(base_chord_name)):
                all_invs = get_inversions(root_notes)
                for inv_name, inv_notes in all_invs.items():
                    if inv_name == inv_key:
                        continue
                    inv_midis = voicing_to_midi(inv_notes, start_octave=3)
                    slash_name = get_chord_name(root_notes, notation_choice, bass_note=inv_notes[0])
                    inv_notes_str = "  •  ".join(format_note(n, notation_choice) for n in inv_notes)

                    ic1, ic2 = st.columns([4, 1])
                    with ic1:
                        st.markdown(f"**{t['inversions'][inv_name]}** — `{slash_name}`  ({inv_notes_str})")
                    with ic2:
                        render_audio_button(
                            t['play_inv'],
                            [inv_midis],
                            step_sec=0.5,
                            note_dur=1.25,
                            btn_color="#0f766e",
                            compact=True,
                        )
                    st.markdown(
                        render_piano_svg(
                            start_octave=3,
                            num_octaves=2,
                            highlights=build_voicing_highlights(root_notes, inv_notes, inv_midis),
                            max_width_px=680,
                        ),
                        unsafe_allow_html=True,
                    )

        st.markdown("---")
