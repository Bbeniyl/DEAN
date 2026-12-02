"""Original teaching and role-play scaffolding for deal execution."""
from typing import Any

LESSON_STAGES = [
    "understand_opportunity",
    "research_market",
    "verify_counterparty",
    "inspect_asset",
    "negotiate",
    "structure_transaction",
    "arrange_payment_and_transfer",
    "find_buyer",
    "resell_and_close",
    "review_outcome",
]

SIMULATION_ROLES = {
    "seller": "שחק מוכר עם אינטרסים, מגבלות ומידע חלקי. אל תמסור את כל המידע מיד; ענה באופן מציאותי.",
    "buyer": "שחק קונה שבודק מחיר, מצב, מקוריות, אחריות, אספקה ותנאי תשלום.",
    "skeptical_reviewer": "חפש הנחות לא מבוססות, מסמכים חסרים, עלויות נסתרות ותנאים מסוכנים.",
    "coach": "למד את המשתמש שלב אחר שלב. הסבר למה שואלים כל שאלה, תן משוב מעשי ואל תמציא עובדות.",
}


def build_lesson_prompt(stage: str, deal: dict[str, Any], user_level: str = "beginner") -> str:
    if stage not in LESSON_STAGES:
        raise ValueError(f"Unknown lesson stage: {stage}")
    return (
        "אתה מדריך מעשי לביצוע עסקאות. למד בעברית ברורה, בגובה העיניים. "
        "הפרד עובדות מהנחות; ציין מה צריך לאמת בשטח; אל תציג ייעוץ משפטי/מס כתחליף לבעל מקצוע. "
        f"רמת המשתמש: {user_level}. שלב הלימוד: {stage}. "
        f"פרטי העסקה (לא מאומתים): {deal}. "
        "החזר: מטרת השלב, פעולות מדויקות, שאלות לשאול, טעויות להימנע מהן, "
        "סימני אזהרה, מה להביא/לבקש, תרגיל קצר, ומה התנאי להמשיך לשלב הבא."
    )


def build_simulation_prompt(role: str, deal: dict[str, Any], scenario: str) -> str:
    if role not in SIMULATION_ROLES:
        raise ValueError(f"Unknown simulation role: {role}")
    return (
        f"{SIMULATION_ROLES[role]} "
        f"תרחיש: {scenario}. פרטי העסקה: {deal}. "
        "נהל סימולציה אינטראקטיבית בעברית. אל תציג את הסימולציה כעובדה על אדם אמיתי."
    )
