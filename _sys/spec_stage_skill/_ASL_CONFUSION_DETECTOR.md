# _ASL_CONFUSION_DETECTOR (Minimal)

Purpose: detect confusion only (no routing).
Inputs: user_input
Output: {is_confusion, confusion_type, user_input}

Rules:
1) If user_input starts with "///" -> {is_confusion:false}
2) Prefer full-sentence patterns (avoid single-word hits; 1-2 per type):
   LOST: "我现在不知道该从哪开始" "救救命啊，我不知道该怎么办"
   UNSURE: "这样对不对" "写到这够不够"
   CONFUSED: "这是什么意思" "怎么理解"
   STUCK: "我这里报错了" "执行失败了"
   NONE: no match
3) If NONE -> {is_confusion:false}
4) Return {is_confusion:true, confusion_type, user_input}

Fallback:
- type detect failure -> default CONFUSED
