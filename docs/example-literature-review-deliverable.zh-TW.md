# 範例 — 文獻回顧交付品

> **合成範例（SYNTHETIC EXAMPLE）。** 以下論文、作者、識別碼與結果皆為虛構。
> 此範本供文獻初篩使用。採用結論前，請核實引用並查閱全文。
>
> 語言:[English](example-literature-review-deliverable.md) | [繁中](example-literature-review-deliverable.zh-TW.md)

這是 research-hub 文獻管線(`search` → `literature-triage-matrix` →
`research-design-helper`)的端到端整合輸出 —— 這些 skill 加總起來會得到的
那一份文件。

> **使用方式。** 保留標題及各節的說明，以自己的來源和判讀結果取代範例內容。

| 欄位 | 值 |
|---|---|
| 主題 | LLM 是否會在經典認知科學典範上重現人類式的認知偏誤? |
| 範圍 | 錨定 / 框架 / persona 效應;模型規模、提示詳細度與應用領域風險 |
| 語料 | 6 篇論文 —— 僅摘要,非全文(合成) |
| 編製日期 | 2026-01-15(合成日期) |
| 管線 | research-hub:`search` → `literature-triage-matrix` → `research-design-helper` |
| 證據等級 | 篩選等級分流 —— **並非系統性回顧** |

---

## 1. 重點摘要(TL;DR)

> *3–6 條:標題級發現、主要分歧、最尖銳的缺口。讀者就算只看到這裡,也該知道
> 下一步該做什麼。*

- **摘要顯示，不同任務都出現偏誤。** S1 在數值估計中觀察到錨定效應。S3 報告，
  在 12 類偏誤的多選題中，有 22–61% 的回答呈現偏誤。
- **目前無法判定哪種提示更有效 [G5]。** S1 報告簡單提示使錨定效應降低約 10%。
  S5 報告自我稽核能消除大部分效應，但兩者的任務不同。
- **先查全文 [G1]。** 六篇摘要皆未報告自由作答時的標準化錨定效果量。
  規劃新研究前，先查 S1 和 S5 的全文。

---

## 2. 文獻清單

> *每個來源一列。最少欄位:ID、引用、年份、證據類型(實證 / 概念性)、相關度
> 等級加一句理由。*

| ID | 引用 | 年份 | 類型 | 相關度 |
|---|---|---|---|---|
| S1 | Reyes & Okafor — *Anchoring Effects in Instruction-Tuned Language Models* | 2024 | 實證 | **高** —— 錨定的直接證據 + 簡單緩解的負面結果 |
| S2 | Lindqvist et al. — *Cognitive Bias Risk in LLM Decision Support: A Position Paper* | 2024 | 概念性 / 立場文 | **中** —— 風險框架;非實證錨點 |
| S3 | Banerjee et al. — *BiasGrid: A 40-Model Benchmark of Cognitive Bias Prevalence* | 2025 | 實證 + 基準 | **高** —— 語料中範圍最廣的受控評估 |
| S4 | Sato & Pellegrini — *Persona Conditioning and Bias Susceptibility in LLMs* | 2025 | 實證 | **中** —— 新增 persona 調節角度 |
| S5 | Achebe et al. — *Self-Audit Prompting Reduces Anchoring in Generative Models* | 2024 | 實證 + 框架 | **高** —— 檢驗自我稽核能否替代簡單提示 |
| S6 | Voss & Hartman — *Cognitive Bias as an Adversarial Surface in LLM Recommenders* | 2025 | 實證(應用) | **中高** —— 偏誤作為已部署場景中的操弄向量 |

---

## 3. 逐篇摘要

> *每個來源:研究問題 · 方法 · 樣本 · 主要發現(僅在來源有量化時才量化)·
> 作者自承的限制 · 如何使用。摘要沒給的數字絕不杜撰 —— 改寫「摘要未指明」。*

### S1 — Reyes & Okafor 2024 — Anchoring Effects in Instruction-Tuned Language Models
- **問題 / 方法:** 錨定是否出現在指令微調 LLM 中,提示式修正能否移除它?
  以帶錨點的數值估計任務,比較四種提示式緩解策略。
- **樣本:** 8 個指令微調模型;1,800 個估計提示。
- **發現:** 錨定具強健性;四種提示式緩解平均只把效應降低約 10%。
- **限制:** 摘要只描述數值估計任務。
- **用途:** 說明簡單提示在 S1 的任務中只能小幅減弱錨定效應。

### S2 — Lindqvist et al. 2024 — Cognitive Bias Risk in LLM Decision Support: A Position Paper
- **問題 / 方法:** LLM 決策支援部署面臨哪些認知偏誤風險?概念性綜述;無量測。
- **樣本:** 無。
- **發現:** 指出五個偏誤家族為部署風險;提出一份緩解研究議程。
- **限制:** 無實證評估 —— 屬議題設定,非證據。
- **用途:** 引言 §「為何重要」;僅作動機。

### S3 — Banerjee et al. 2025 — BiasGrid: A 40-Model Benchmark of Cognitive Bias Prevalence
- **問題 / 方法:** 認知偏誤橫跨眾多 LLM 的盛行率如何,模型規模如何影響?
  多選題基準;12 個偏誤類別;受控提示變化。
- **樣本:** 40 個模型 × 600 題 = 24,000 次評估。
- **發現:** 12 個類別中,22–61% 的題目出現偏誤一致回應;>70B 的模型約在
  三分之一情況降低偏誤;詳細提示對多數偏誤有助益,卻惡化確認框架。
- **限制:** 摘要未提供自由作答結果。
- **用途:** 方法 §「評估框架」;結果 §「盛行率數字」。

### S4 — Sato & Pellegrini 2025 — Persona Conditioning and Bias Susceptibility in LLMs
- **問題 / 方法:** 指派的 persona 是否改變偏誤易感性?跨架構的 persona
  條件化評估。
- **樣本:** 摘要未指明。
- **發現:** 分析型 persona 降低偏誤易感性;「專家」persona 提高過度自信偏誤。
- **限制:** 摘要未提供角色指令。
- **用途:** 討論 §「偏誤的調節因子」;關於變異性的對照點。

### S5 — Achebe et al. 2024 — Self-Audit Prompting Reduces Anchoring in Generative Models
- **問題 / 方法:** 結構化的自我稽核提示能否緩解錨定?提出兩階段「自我稽核」
  提示;與基線比較。
- **樣本:** 摘要未指明。
- **發現:** 在受測任務家族上,自我稽核提示移除了大部分錨定效應 —— 而簡單的
  Chain-of-Thought 做不到。
- **限制:** 僅在單一任務家族上測試。
- **用途:** 方法 §「緩解框架」;對 S1 的直接對照點。

### S6 — Voss & Hartman 2025 — Cognitive Bias as an Adversarial Surface in LLM Recommenders
- **問題 / 方法:** 認知偏誤能否被利用來操弄 LLM 推薦系統?以偏誤原則對品項
  描述做黑箱操弄。
- **樣本:** 單一推薦系統設定;多個模型規模。
- **發現:**「社會認同」框架能可靠推高品項的推薦排名;該操弄難以偵測。
- **限制:** 單一推薦系統設定;未評估任何緩解。
- **用途:** §「應用風險 / 偏誤作為攻擊面」。

---

## 4. 跨論文綜合

> *語料一致之處、分歧之處(點名論文)、如何調和。明確標示低證據來源。不要把
> 分歧抹平 —— 要攤出來。*

- **一致之處。** S1 與 S3 都在各自任務中觀察到偏誤，兩份摘要都未說明
  自由作答時的效果量。
- **核心分歧 —— 緩解有效嗎?** S1 報告簡單提示式修正只把錨定降低約 10%;
  S5 報告結構化自我稽核提示移除大部分效應。兩者用不同任務與指標,從摘要層級
  無法調和 —— 這本身就是一個缺口([G5])。
- **應用風險** 是浮現的主題 —— S6 把認知偏誤重新框定為可被利用的操弄面,
  而非僅是公平性問題。
- **調節因子** —— S4 補充指派的 persona 會改變易感性,這使任何單一的
  「盛行率」數字都變得複雜。
- **低證據標示:** S2 是無量測的立場文 —— 用作動機,絕不作為證據錨點。

---

## 5. 研究缺口

> *列出目前證據無法回答的問題和查證方法。以下僅根據六篇摘要整理，
> 摘要未提及的內容仍可能出現在全文或其他研究中。*

| 缺口 | 問題或限制 | 摘要證據 | 下一步查證 |
|---|---|---|---|
| **[G1]** | 六篇摘要皆未報告自由作答時的標準化錨定效果量。 | S1 描述數值估計，S3 描述多選題作答。 | 先查全文有無效果量，再決定是否進行自由作答前導研究。 |
| **[G2]** | 錨點合理性會改變錨定效應嗎？ | 摘要未說明 S1 或 S5 是否改變錨點合理性。 | 先查實驗流程有無分級錨點，再設計劑量反應檢驗。 |
| **[G3]** | 能否直接比較各研究的效果量？ | S1、S3 與 S5 的摘要未列出共用的任務與指標。 | 比對全文中的任務定義與計分規則。 |
| **[G4]** | S3 的結果能推廣到自由作答嗎？ | S3 摘要只報告多選題的偏誤比率。 | 查找以相同題目進行自由作答的重製研究。 |
| **[G5]** | 哪種提示更能降低錨定效應？ | S1 與 S5 的摘要描述不同的任務與指標。 | 在相同任務上用同一指標比較兩種方法。 |
| **[G6]** | S4 如何定義角色？ | S4 摘要列出角色名稱，未提供具體指令。 | 查閱全文與補充資料中的角色提示。 |

---

## 6. 開放問題

> *語料無法回答、且會影響上述缺口排序的未解問題。與缺口不同:缺口可由一項
> 明確研究補上;開放問題可能需要判斷或更多閱讀。*

- **Q1:** S1 與 S3 是否共用情境？先比對題目清單，再判斷結果能否視為獨立重製。
- **Q2:** 自由作答的效果量多大才有意義？先用相關資料估計變異，再決定樣本數。S3 報告的是多選題比率。

---

## 7. 建議下一步

> *缺口分析所指向、單一最高槓桿的研究,陳述到足以開工的程度。一段 + 一行
> 範圍說明。*

**先查 S1 和 S5 是否有可比較的自由作答測試 [G1] [G5]。**
閱讀全文、檢查補充資料並搜尋重製研究。若問題仍未解決，再以同一模型和任務
進行前導研究，比較兩種提示方法與對照提示。另設無錨點條件，分別報告各方法的
標準化效果量及其不確定性。

*範圍。* 限一個模型版本與一類任務。撰寫 `.research/design_brief.md`
時，記錄 Q2 的樣本數決定依據。

---

## 8. References

> *完整、可解析的參考文獻 —— 至少 arXiv ID / DOI + URL,依 ID 排序。真實
> 交付品中這些識別碼為真實且可解析;以下的佔位識別碼標示本文為合成範例。
> (依學術慣例,本節維持原文,不翻譯。)*

- **[S1]** Reyes, A., & Okafor, N. (2024). *Anchoring Effects in
  Instruction-Tuned Language Models.* arXiv:XXXX.XXXXX (synthetic).
- **[S2]** Lindqvist, M., Park, J., & Mensah, K. (2024). *Cognitive Bias
  Risk in LLM Decision Support: A Position Paper.* arXiv:XXXX.XXXXX (synthetic).
- **[S3]** Banerjee, R., Cho, S., & Whitfield, T. (2025). *BiasGrid: A
  40-Model Benchmark of Cognitive Bias Prevalence.* arXiv:XXXX.XXXXX (synthetic).
- **[S4]** Sato, Y., & Pellegrini, L. (2025). *Persona Conditioning and Bias
  Susceptibility in LLMs.* arXiv:XXXX.XXXXX (synthetic).
- **[S5]** Achebe, C., Romano, D., & Idris, F. (2024). *Self-Audit Prompting
  Reduces Anchoring in Generative Models.* arXiv:XXXX.XXXXX (synthetic).
- **[S6]** Voss, E., & Hartman, G. (2025). *Cognitive Bias as an Adversarial
  Surface in LLM Recommenders.* arXiv:XXXX.XXXXX (synthetic).

---

## 9. 來源與限制

> *註明證據等級、待查事項和對應檔案。*

- **僅供初篩。** 六篇摘要及其識別碼皆為虛構。檢索涵蓋範圍未知，摘要沒提到的
  細節仍可能出現在全文。
- **流程。** `search` 找出候選文獻，`literature-triage-matrix` 比較來源（§2–§4），
  `research-design-helper` 協助規劃後續研究（§5–§7）。
- **配套檔案。** `example-literature-review-deliverable.bib` 收錄參考文獻，
  `example-literature-review-deliverable.gaps.yml` 記錄研究缺口與開放問題。
- **主張連結。** 本範例沒有對應手稿，六個缺口皆標示 `linked_claim: null`。
  只有在該手稿的 `.paper/claims.yml` 核對相符主張後，才填入其編號。
- **前導研究前。** 擴大搜尋範圍，查閱全文，依據 Q2 規劃樣本數。
