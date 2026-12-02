# Medical LLM trial coding standard v1.5

Effective 2026-11-17 after explicit Codex, Claude, and DeepSeek approval of R3. The complete rule body below is byte-identical to the approved candidate body. This freezes the independently coded full-cohort workflow; original coding and Word remain unchanged.

Approved candidate SHA256: 8845b0c5a7156819447ba0622161279051463d5d2ca613162b3813f2f28277cb. Approval sources and exact final-file hash are recorded in STANDARD_v1.5_APPROVAL.json. Claude approved the supplied visible text; the courier verifies the transmitted payload hash, without claiming that Claude recomputed it. The ten pilot cases are calibration examples, not unseen reliability-validation records.

## G 通用及来源规则

G01 使用主持锁定的归档packet全文，包含描述、干预、结局、资格和可用结果；保存NCT、source version、record SHA256、packet标识及来源覆盖状态。不得以历史讨论记忆代替全文阅读，不凭链接标题补全未提供附件。

G02 明确测量计划可来自任何栏目；研究目的、功能、背景风险、伦理筛查、系统安全设计本身不证明测量。正文完整而未找到符合条件的测量，才可作相应否定判断。

G03 每字段保存值、≤30汉字的短理由、原文摘录/L-ID和规则版本；多选成员各有证据。SET用JSON数组及独立状态，不把UNCLEAR当成员。

G04 NO表示在充分覆盖的来源中未识别符合定义的测量/条件；NOT_REPORTED表示应描述的信息未报告；UNCLEAR表示相关陈述不足、冲突或来源缺口妨碍判断；NA表示不适用。事件细节采用E规则及附录4专门汇总，不能将缺报告解释成实际无事件。

G05 主字段描述计划测量；实际发生次数、分析人数和结果另存，不把实际通用AE或其分母移入另一计划事件。结果部分可帮助理解测量对象，但不凭结果值反造原本未说明的操作定义或计划。

G06 SINGLE的MULTIPLE必须列成员；SET保存已支持成员及另外的未定候选。不得用自由文本代替枚举；无法执行记CODING_FAILED，不能混作资料不清。

G07 独立初判、讨论修订、最终共识分别保留；不得按多数票、期望分布或审稿偏好选值。规则分歧由已授权三方裁定，来源信息无法判明则保留UNCLEAR/NOT_REPORTED，不要求作者猜测事实。

G08 每次变更先登记RENAME、REDEFINE或应用澄清及受影响字段/依赖；可能改变成员归属的新操作边界保守按REDEFINE。规则确认后对所有已完成记录的受影响字段独立复核，保留旧值；未验证的旧标签不能批量迁入。

G09 信息清楚但超出功能/类别边界时记SCHEMA_GAP并建议具体名称，不设空泛Other。外部注册平台原始OTHER原样保留，不当本研究类别。

G10 来源覆盖逐模块记录FULL_AVAILABLE_ARCHIVE / LIMITED / UNKNOWN及缺失内容；FULL_AVAILABLE_ARCHIVE只代表当前可用归档完整，不声称全球资料齐全。主持来源清单标为受限的记录，凡可能由省略栏目改变的“未测/未报告/无条件”字段须UNCLEAR并标SOURCE_LIMITATION；已有明确阳性证据仍保留，不整条一律UNCLEAR；仅缺resultsSection而protocol充分时，不自动推翻计划字段，实际结果仍未知。

## C 用途、推断对象和比较

C01 使用者按干预角色分PATIENT、PUBLIC、CLINICIAN、STUDENT、RESEARCHER、CAREGIVER；同等主要角色MULTIPLE并列成员。角色由其在本研究中的任务决定，不仅由职业决定。

C02 主要功能按明确首要目标及交付内容判定，依附录1；同等主要功能MULTIPLE。不能仅因发生在教学、临床或研究场所决定功能。

C03 路径按谁在真实照护中接收或使用内容判断，与是否预生成无关；仅研究任务不影响真实照护→RESEARCH_ONLY，静默观察→SHADOW，临床人员审核或决策→CLINICIAN_REVIEW_OR_DECISION，患者/公众等直接接收→DIRECT_RECIPIENT，无人工决定而执行照护行动→AUTOMATED_ACTION；并列MULTIPLE。

C04 推断单位先记录“被评价实体＋主要问题”：有界计算工具的输出性能、界面可用性或工具接受度→MODEL_OR_COMPONENT；明确问临床人员/学习者借助LLM的任务表现→HUMAN_LLM_TEAM；明确问实际交付的教育、决策支持、治疗或照护流程干预效果/接受度→LLM_ENABLED_SERVICE_OR_SYSTEM，包括临床人员中介交付的服务。患者结局本身不能把TEAM改成SERVICE，临床人员接收内容也不能排除SERVICE；依问题对象和交付内容判断，不从对照、结局领域、名称或组件数量倒推，同等主要对象不同则MULTIPLE，真实无法区分则UNCLEAR，次要结局不自动扩大单位。

C05 每项主要问题与实际预设对比配对，并记contrast_design及所支持的描述/效果主张；同一对比可支持多个问题，未配对者明列。比较类型按附录3判定，不能为了适配设计倒造研究问题。

C06 相关性判断该对比能否回答对应问题；组成不同不自动降低服务问题相关性，同任务经验/情境差异只有使该问题无法解释时才降级。RELEVANT不表示贡献隔离、随机化或低偏倚。

C07 贡献区分独立按目标任务/功能、信息内容、接触剂量/机会、人员及非LLM环境匹配评估：HIGH为目标任务/功能及非LLM环境较好匹配，PARTIAL为核心任务/照护保留但有重要未匹配内容、接触或支持，LOW为目标功能或整套支持包基本未匹配。比较固有的模型身份或人/模型提供者替代本身不作为非LLM失配，但新增接触、内容或支持仍须评估，不因被称为“预设干预差异”而豁免；未报告维度另记未知，仅当足以改变等级时UNCLEAR。比较类型不自动决定等级，HIGH不是完全因果隔离，随机化/自选偏倚另存，仅共享背景照护不足HIGH。

C08 对照可包括并行随机/非随机、合适交叉期或同病例独立输出的比较；参考诊断标签是测量基准，不是干预对照。预先规定的初始/修订计划配对可支持“改变多少”的描述问题，#6可RELEVANT，但不提供无辅助反事实，贡献为NA；#7只汇总有贡献可评价对照的项目，排除过程配对NA且报告适用覆盖数。

C09 逐问题判比较适用性：不提出比较主张、也不需要对比或过程配对即可成立的纯描述问题为NA；需要比较才能成立的主张明确缺相应对比为NOT_RELEVANT，是否有对比不明为UNCLEAR，其余判RELEVANT/PARTIALLY_RELEVANT。#6排除NA问题汇总并报告适用数，全部NA才#6=NA；#7无贡献可评价对照时NA，可评价对比等级不同则VARIABLE_ACROSS_COMPARISONS并列等级，HIGH与不适用NA并存不构成VARIABLE。

## I 模型、暴露及人工工作

I01 模型身份分MULTIPLE_VERSIONS_TRACKED、FIXED_VERSION_OR_BUILD、FAMILY_OR_PRODUCT_ONLY、MODEL_UNNAMED。名称须识别实际LLM家族/模型产品；包装应用名只有明确等于模型身份才合格，ChatGPT-level等性能类比不合格，动态产品名不推定固定版本；真正不清楚名称所指时UNCLEAR。

I02 OBJECTIVE_USE须明确日志、调用/使用计数或可观察交互记录；日志即使用于主题分析仍记录了使用。SELF_REPORTED_USE须测实际使用，DELIVERY_ONLY须有发送/交付记录；仅分组、提供账号、开放访问或规定使用不证明这些测量，声称依据互动监测但方式不详为UNCLEAR。

I03 BOUNDED_EXPOSURE只用于设计明确的固定单次/固定场景或离线有界暴露，且无更高等级实际使用测量。仅研究持续六天/两周、首次计划或使用后立即评估，不足证明固定暴露边界。

I04 单组按OBJECTIVE_USE＞SELF_REPORTED_USE＞BOUNDED_EXPOSURE＞DELIVERY_ONLY＞NOT_REPORTED；有关陈述不足以确定应处等级时UNCLEAR，不用排序消除未知。同等主要适用干预组不同则VARIABLE_ACROSS_ARMS，保存成员；无LLM对照组不制造暴露异质性。

I05 人工工作须在受评干预交付/任务流程中明确要求处理模型内容的审核、修订、解释或合成；仅“用LLM完成自己的任务”不自动证明共同制作。明确有工作但未测量→REQUIRED_NOT_MEASURED；测更正/编辑→CORRECTION_EDITING，测相应时间/负担→TIME_WORKLOAD，两者→BOTH。

I06 NO_REQUIRED_HUMAN_WORK须明示无需人工处理，或点明自动生成/校验/送达的实际交付步骤及接收端，完整链条无人工处理关卡；仅组件架构、直接/独立使用、未提审核不足，未写至接收端或链条有缺口/冲突则UNCLEAR。NA仅用于没有任何模型内容进入当前受评交付/任务流程的情形并说明原因，不能代替流程不明；一般服务时间、人员福祉、开发期训练文本、事后研究评分不算必需内容处理工作，一般工作指标另存。

I07 混合live/非live研究的#11/#12只汇总live干预流程，与#8/#9范围一致；非live实施证据另表保存，纯研究/影子研究则汇总其研究流程。#10仍覆盖受评模型身份；不得以回顾离线BOUNDED或研究评分补足live暴露/工作证据。

## P 构念和评价层次

P01 按被测对象判阶段：模型产出表现为输出，人接收后的理解/体验/意向/技能为反应，真实决策或执行为行动；暴露本身另按I规则。

P02 模拟中人员病例表现为人类反应，真实照护行动为行动；是否构成错误事件另按E规则，不以阶段排除模拟错误。

P03 健康包括症状、体征、功能、生活质量、疾病结局和实际医疗利用；须测干预后状态，纯基线/入选标准不纳入。一般接触时长/问题数量属于照护过程，不能自动称健康利用结局。

P04 预约、联系、意向不能证明服务已完成；复合终点保存组成及能否分别识别。干预有长期健康目标不证明实际测量该目标。

P05 同一构念可有多个领域标签但只算一个构念；只有共享构念时SHARED_CONSTRUCT_ONLY并列领域。

P06 共同测量健康与较早阶段须至少两个可区分构念；不同ID不保证不同构念，同一ID可包含可辨认分量。不得同一构念自配成共同测量。

P07 仅暴露日志归实施测量，不自动人类反应；审核、编辑及其用时可支持#12，构念阶段须按实际被测对象：审核负担/编辑表现为HUMAN_RESPONSE，即使在live场景；明确测真实临床决定或执行行为（含最终治疗方案改变）才为ACTION。不能把所有live编辑判行动，亦不能把真实决策仅因含编辑就判反应；同一构念只计一次，模拟表现仍按P02。

P08 焦虑按测量目标区分症状负担与信息/程序相关反应；不由焦虑成因、量表名称或人员身份单独决定。缺少目标构念信息时UNCLEAR，明确症状目标不额外要求证明成因。

P09 患者、公众、照护者及接受自身健康支持的临床人员/学生都可有健康测量；代理报告的健康主体仍是被代理者。

P10 共同测量可涉及不同参与者，但须属于同一受评干预；记录population-split，不声称个体链接或中介关系。

P11 #3含任何live路径时，#8/#9只由live构念判断；研究部分不能补足live健康/早期构念。live结局归属不明则UNCLEAR；仅RESEARCH_ONLY/SHADOW为RESEARCH_OR_SHADOW。

P12 live未共同测量必须注明health-only、earlier-stage-only、shared-construct-only或no-qualifying-outcome，映射见附录4，不能统称proximal或Other。

## E 计划错误及不良事件

E01 事件为计划识别、判定或计数的LLM相关错误、不良发生及其拦截；系统有安全模块、背景讨论风险或研究宣称安全不足以证明事件测量，不据计划推断已发生伤害。

E02 逐输出/病例依据参考标签、答案或临床准则判错可纳入，包括模拟；一般质量均分、无正确性依据的专家差异不足。先判纳入，再判定义充分，不能把缺细节等同没有测量。

E03 类型为OUTPUT_ERROR_UNUSABLE、TECHNICAL_DISRUPTION、BIAS_FAIRNESS、PRIVACY_DATA_SECURITY、HUMAN_INTERCEPTION、CLINICAL_ACTION_ERROR、PATIENT_HARM、SAFETY_TYPE_UNSPECIFIED；未知候选另存，不混入SET。

E04 OUTPUT_ERROR_UNUSABLE包括经参考标签、答案或临床准则判为错误/不准确的输出，以及已输出但不能完成任务的内容；并非只有完全不可用才纳入。系统无响应/运行/路由故障为TECHNICAL_DISRUPTION，正常平均延迟不自动为故障事件。

E05 人工拦截须计划识别并纠正/阻止不安全输出或行动；例行审核、编辑、转人工或事后告知不准确回答本身不足。

E06 患者伤害须明确计划评价其与LLM干预的关系；一般AE、疾病恶化、治疗毒性、风险排除标准不能自动成为LLM伤害。未说明关系的AE可存候选，实际AE结果与计划事件分开。

E07 有已识别事件→IDENTIFIED并另存候选；无已识别但有候选→UNCLEAR；两者均无且来源充分→NONE_IDENTIFIED。来源缺口严格按G10：省略关键计划测量栏目妨碍判断时UNCLEAR并注明SOURCE_LIMITATION，不虚构候选；仅缺实际resultsSection而计划资料充分，不据此将计划事件改UNCLEAR。

E08 临床行动错误须可辨认不当决定、延误、遗漏、禁忌或不必要行动；一般教育测试低分不是事件。是否真实实施另存，模拟不等于实际伤害。

E09 学习者综合能力测试属反应；逐例判LLM辅助决策错误可兼有事件，但须能辨认具体临床判错对象及答案/准则。仅称“正确临床决定百分比”而没有可辨认判错依据时保留候选UNCLEAR，不凭百分比补出rubric。

E10 每项事件保存ID、对象、定义、检测、严重度、关联单位、时间及分母；EXPLICIT须有判错对象和可重复使用的依据，PARTIAL为明确错误对象但只说不准确/错误率等，NOT_REPORTED为定义未报告。明确诊断目标及命名参考标签可满足EXPLICIT，不普遍要求数字阈值或公开全部答案；若事件本身依赖连续值阈值，则阈值缺失确实影响充分性。

E11 严重度须为临床后果程度或分级，允许预期后果等级；文本质量分不等于严重度，不能以“未发生实际伤害”否认计划严重度评价。

E12 时间须对应事件观察窗，明确会话/病例窗口或事件所在结局的timeFrame可纳入。分母EXPLICIT需明确评价/风险单位及计数总体，DERIVABLE需源文给出审查单位和可计数记录/机会集合；样本N或从“准确率”常识猜单位不足，计划无需已有实际数；无分母陈述NOT_REPORTED、相关陈述有冲突/歧义UNCLEAR。

E13 逐事件及试验细节状态按附录4；NO仅为明确不记录/不分级，缺报告不是NO。候选或来源限制不能被误填NA，已识别事件的明确细节不被候选覆盖。

E14 最远已指定临床阶段依OUTPUT、INTERCEPTION、ACTION、PATIENT_HARM；只有技术/隐私/偏倚而不能定位临床阶段为NON_CLINICAL_SYSTEM_EVENT，类型未详为STAGE_UNSPECIFIED。此字段不声称所有可能事件的最高严重度。

E15 分别报告输出错误、技术事件、拦截、行动错误、患者伤害；总事件测量比例不得称患者安全或实际伤害发生率。

E16 试验级细节须附已识别事件覆盖数及未定候选数；#18的MODEL指事件关联有界模型/工具输出（含融合工具，须标non-LLM components included），TEAM指关联人员使用LLM所完成的任务/决定，SERVICE指关联被交付的干预/照护链条，OUTCOME_ONLY指明确纳入的事件仅关联结局而未指定上述单位。均为计划关联而非因果归因；MODEL不表示纯LLM造成错误，#18由事件对象独立判断，不从#4复制。

E17 完整性五项为定义、检测、严重度、时间、分母，同一事件同时满足才完整；PARTIAL定义不完整，DERIVABLE分母可满足，关联单位另报。禁止跨事件拼接或创造质量总分，ANY/ALL依附录4。

## R 接收者反应

R01 患者、公众、非专业照护者及接受自身健康支持的临床人员/学生适用；审核后交付亦纳入且另存路径。专业任务/课程学习的知识、信任可为一般反应，不自动适用这八个健康接收者域。

R02 分别编码理解/知识/回忆、健康素养、信任、满意度、信息/程序焦虑、决策冲突、感知有用、自我效能：YES/NO/UNCLEAR/NA。

R03 可读性不替代理解，知识不等于素养，易用性不等于满意/有用，自信不等于对模型信任；按实际构念而非工具名称编码。

R04 八域不穷尽所有人类反应；八项NO不等于没有反应测量，额外构念单列。

R05 无适用接收者为NA，适用性不明为UNCLEAR；适用但未测且来源充分为NO。试验汇总及直接接收亚组依附录4，不能用含direct路径筛选混合后的YES。

## A 可及性

A01 入排条件明确要求设备、网络、数字能力、指定语言分别YES；充分来源未陈述要求为NO，显示“No requirement stated”，不是证明无障碍。省略资格细节造成无法判断时UNCLEAR。

A02 保存ownership、provided、self-operated、caregiver-assisted及证据；研究提供设备不等于要求个人拥有，允许照护者帮助不等于必须本人操作。不从平台、国家、年龄或招募渠道猜限制。

## N 命名及版本

N01 显示名描述具体特征；信息不足与类别缺口分开，MULTIPLE必须列成员，不设空泛Other。

N02 原机器码及显示名用明确映射连接；外部OTHER仅为原始值。新功能枚举/成员边界不是纯改名。

N03 joint measurement不表示个体链接；planned events不表示已观察伤害。候选确认、规则版本、来源覆盖及独立提交状态均须可追溯。

## 附录1 功能枚举与边界

| 机器码 | 显示名及定义 |
|---|---|
| DIAGNOSIS_AND_TREATMENT_DECISIONS | Diagnosis and treatment decisions：生成/支持诊断、治疗选择，优先目标为决定本身。 |
| PATIENT_EDUCATION | Patient education：解释疾病、治疗、健康知识，以信息理解为主要用途。 |
| COUNSELING_AND_PSYCHOSOCIAL_SUPPORT | Counseling and psychosocial support：心理、情绪或行为支持；对话形式本身非判据。 |
| CLINICAL_DOCUMENTATION | Clinical documentation：记录/总结临床接触，形成病历或文书。 |
| SKILLS_TRAINING_AND_SIMULATION | Skills training and simulation：以特定能力练习、模拟患者或技能训练为主要目的。 |
| EDUCATIONAL_CONTENT_DEVELOPMENT | Educational content development：制作供学习者/教师教学使用的材料。 |
| LEARNER_TASK_ASSISTANCE | Learner task assistance：主要交付物用于完成学习/课程要求的真实任务；以实际研究问题、方案、分析、论文研究成果为主要目的则RESEARCH_SUPPORT，即使属于学位要求。按交付物目的而非“论文/综述”标题或学生身份判断，特定技能训练及教学材料归对应类，两个目的同等主要且可区分才MULTIPLE。 |
| TRIAGE_AND_SELF_ASSESSMENT | Triage and self-assessment：紧急程度、就医去向或健康自评。 |
| CARE_MANAGEMENT | Care management：持续随访、自我管理、依从性或照护协调。 |
| RESEARCH_SUPPORT | Research support：支持研究任务，非临床照护交付。 |
| CARE_COMMUNICATION_AND_ADMINISTRATION | Care communication and administration：非临床决策性信息采集、流程消息、预约、计费/授权；教育/治疗/心理支持内容为主则归相应功能。 |

明确超出边界用SCHEMA_GAP，不把旧WORKFLOW_OTHER批量映射到新增类。

## 附录2 完整32字段及允许值

所有SINGLE均允许UNCLEAR。SET字段#13/#16/#18传输时`value=null`、`members=[]`或已支持成员数组，`state`仅允许IDENTIFIED、NONE_IDENTIFIED、UNCLEAR、NA、NOT_REPORTED：#13有事件用IDENTIFIED、无事件用NONE_IDENTIFIED、不明用UNCLEAR；#16/#18有已支持方法/关联成员用IDENTIFIED，事件存在但方法全未报用NOT_REPORTED，无适用事件用NA，无法判明用UNCLEAR。已支持成员不能因另有候选丢失；候选及源缺口另存，MULTIPLE与VARIABLE的成员也须用完整枚举，禁止MODEL/SERVICE/BOUNDED等缩写或中文替代码；具体传输结构由统一COMPACT_TRANSPORT_SCHEMA.md定义，不改变本规则语义。

使用者六类唯一机器码映射：患者→PATIENT；公众→PUBLIC；临床人员→CLINICIAN；学生→STUDENT；研究人员→RESEARCHER；非专业照护者→CAREGIVER。功能显示名到唯一机器码的映射已列附录1，不允许自行创造近义机器码。

| # | 字段 | 类型和允许值 |
|---|---|---|
| 1 | user | SINGLE：PATIENT、PUBLIC、CLINICIAN、STUDENT、RESEARCHER、CAREGIVER、MULTIPLE |
| 2 | function | SINGLE：附录1十一类、MULTIPLE、SCHEMA_GAP |
| 3 | action_exposure_newcode | SINGLE：RESEARCH_ONLY、SHADOW、CLINICIAN_REVIEW_OR_DECISION、DIRECT_RECIPIENT、AUTOMATED_ACTION、MULTIPLE |
| 4 | claim_scope_newcode | SINGLE：MODEL_OR_COMPONENT、HUMAN_LLM_TEAM、LLM_ENABLED_SERVICE_OR_SYSTEM、MULTIPLE |
| 5 | comparison_question_newcode | SINGLE：COMPONENT_CONFIGURATION、MATCHED_NON_LLM、HUMAN_SAME_TASK、AUGMENTED_VS_UNASSISTED_WORKFLOW、ACTIVE_DIFFERENT_COMPONENTS、USUAL_OR_NO_INTERVENTION、MULTIPLE、NO_CONCURRENT_COMPARATOR |
| 6 | comparator_claim_alignment_newcode | SINGLE：RELEVANT、PARTIALLY_RELEVANT、NOT_RELEVANT、NA |
| 7 | llm_contribution_identifiability_newcode | SINGLE：HIGH、PARTIAL、LOW、VARIABLE_ACROSS_COMPARISONS、NA |
| 8 | evaluation_level_newcode | SINGLE：RESEARCH_OR_SHADOW、LIVE_JOINT_HEALTH_EARLIER、LIVE_WITHOUT_JOINT_HEALTH_EARLIER；后者需子型 |
| 9 | pathway_measurement_newcode | SINGLE：OUTPUT_ONLY、HUMAN_RESPONSE_ONLY、ACTION_ONLY、HEALTH_ONLY、SHARED_CONSTRUCT_ONLY、MULTIPLE_STAGES_WITHOUT_HEALTH、HEALTH_AND_DISTINCT_EARLIER_STAGE、NO_QUALIFYING_OUTCOME |
| 10 | model_update_handling_newcode | SINGLE：MULTIPLE_VERSIONS_TRACKED、FIXED_VERSION_OR_BUILD、FAMILY_OR_PRODUCT_ONLY、MODEL_UNNAMED |
| 11 | exposure_fidelity_newcode | SINGLE：OBJECTIVE_USE、SELF_REPORTED_USE、DELIVERY_ONLY、BOUNDED_EXPOSURE、NOT_REPORTED、VARIABLE_ACROSS_ARMS |
| 12 | human_verification_work_newcode | SINGLE：CORRECTION_EDITING、TIME_WORKLOAD、BOTH、REQUIRED_NOT_MEASURED、NO_REQUIRED_HUMAN_WORK、NA、VARIABLE_ACROSS_ARMS |
| 13 | llm_event_domains_newcode | SET：E03八类；空集配NONE_IDENTIFIED或UNCLEAR，有已识别类型配IDENTIFIED |
| 14 | highest_llm_event_stage_newcode | SINGLE：OUTPUT、INTERCEPTION、ACTION、PATIENT_HARM、NON_CLINICAL_SYSTEM_EVENT、STAGE_UNSPECIFIED、NONE_IDENTIFIED |
| 15 | event_definition_newcode | SINGLE：EXPLICIT、PARTIAL、NOT_REPORTED、NA；另存逐事件和覆盖 |
| 16 | event_ascertainment_newcode | SET：CLINICAL_REVIEW_BLINDED、CLINICAL_REVIEW_UNBLINDED、CLINICAL_REVIEW_BLINDING_UNSTATED、CLINICAL_RECORD、REFERENCE_STANDARD、SYSTEM_LOG、USER_REPORT |
| 17 | event_severity_newcode | SINGLE：YES、NO、NOT_REPORTED、UNCLEAR、NA |
| 18 | event_attribution_newcode | SET：MODEL、TEAM、SERVICE、OUTCOME_ONLY；显示Planned event association |
| 19 | event_timing_newcode | SINGLE：YES、NO、NOT_REPORTED、UNCLEAR、NA |
| 20 | event_denominator_newcode | SINGLE：EXPLICIT、DERIVABLE、NOT_REPORTED、NA |
| 21 | pr_understanding | SINGLE：YES、NO、UNCLEAR、NA |
| 22 | pr_health_literacy | SINGLE：YES、NO、UNCLEAR、NA |
| 23 | pr_trust | SINGLE：YES、NO、UNCLEAR、NA |
| 24 | pr_satisfaction | SINGLE：YES、NO、UNCLEAR、NA |
| 25 | pr_anxiety_response | SINGLE：YES、NO、UNCLEAR、NA |
| 26 | pr_decisional_conflict | SINGLE：YES、NO、UNCLEAR、NA |
| 27 | pr_usefulness | SINGLE：YES、NO、UNCLEAR、NA |
| 28 | pr_self_efficacy | SINGLE：YES、NO、UNCLEAR、NA |
| 29 | smartphone_or_mobile_device | SINGLE：YES、NO、UNCLEAR |
| 30 | internet_or_network_access | SINGLE：YES、NO、UNCLEAR |
| 31 | digital_capability_or_literacy | SINGLE：YES、NO、UNCLEAR |
| 32 | explicit_named_language_requirement | SINGLE：YES、NO、UNCLEAR |

## 附录3 比较类型的互斥操作顺序

1. 每个实际主要对照单独分类；没有同期干预/同病例独立输出对照时NO_CONCURRENT_COMPARATOR，描述性初始/修订过程配对另记，不制造一个对照臂。混合试验中此过程配对不作为MULTIPLE的类型成员，#6仍逐问题判断。
2. 同一目标人员任务或照护流程保留，比较有/无LLM帮助→AUGMENTED_VS_UNASSISTED_WORKFLOW；帮助可经患者准备改善共同照护流程，不限专业人员直接操作LLM。两臂都有患者、问卷或无关常规医疗不足成立。
3. 独立LLM对人执行同任务→HUMAN_SAME_TASK；若双方都是有/无辅助的人类任务则用第2条。
4. 仅LLM配置差异→COMPONENT_CONFIGURATION；同产品/任务且目标内容、形式及非LLM组件实质匹配的非LLM替代→MATCHED_NON_LLM；同目的但重要交互/交付组件不同的主动干预→ACTIVE_DIFFERENT_COMPONENTS。
5. 完整目标干预对无相应干预或非匹配通常照护→USUAL_OR_NO_INTERVENTION；外部NO_INTERVENTION臂名不决定本分类。多种主要对照类型MULTIPLE，保存全部成员及设计。

## 附录4 汇总和支撑表

1. 问题相关性：先按C09判适用性，无需比较或过程配对的纯描述问题NA并排除汇总，保存总问题数、适用数及NA原因；比较性主张明确没有对应对比NOT_RELEVANT，不能以NA豁免。适用问题至少一个完全相关对比→RELEVANT，仅部分支持→PARTIALLY_RELEVANT，均不支持→NOT_RELEVANT，无法判断→UNCLEAR；全部适用题R→R、全部N→N、其余已定组合→PARTIALLY_RELEVANT，决定性未知→UNCLEAR，全部题NA才#6=NA。
2. 贡献：只汇总contribution_applicable=true的主要对照；全部同等级取该级，不同级取VARIABLE_ACROSS_COMPARISONS并列成员，决定性未知为UNCLEAR，全不适用NA。保存总问题/对比数、可评价数及各NA原因；不相加成质量分，不把NA作为等级成员。
3. 构念：先查健康＋不同早期构念，再查多个早期阶段；仅单一跨域构念SHARED_CONSTRUCT_ONLY。live未共同测量时HEALTH_ONLY→health-only，OUTPUT_ONLY/HUMAN_RESPONSE_ONLY/ACTION_ONLY/MULTIPLE_STAGES_WITHOUT_HEALTH→earlier-stage-only，SHARED_CONSTRUCT_ONLY→shared-construct-only，NO_QUALIFYING_OUTCOME→no-qualifying-outcome；未知不塞入剩余组。
4. 事件细节：NONE_IDENTIFIED时#14=NONE_IDENTIFIED、#15–20=NA（SET为空、status=NA）；EVENT_STATUS=UNCLEAR时无法确定的阶段/细节UNCLEAR。IDENTIFIED时严重度/时间任一YES→YES，否则任一UNCLEAR→UNCLEAR，否则全部NO→NO，否则NOT_REPORTED；已识别事件定义取最佳有证据等级EXPLICIT＞PARTIAL＞NOT_REPORTED，分母EXPLICIT＞DERIVABLE＞NOT_REPORTED，未知可能提升最佳等级时UNCLEAR，附逐事件覆盖。
5. 完整性：同一事件五要素充分YES；任一明确缺项/未报告或定义PARTIAL则NO；无确定缺项但有未定项UNCLEAR。ANY有YES→YES，否则未定可能→UNCLEAR，否则NO；ALL有确定不完整→NO，否则未定→UNCLEAR，否则YES；无事件两者NA、总体存在性不明两者UNCLEAR。候选/来源缺口不能盖过已知完整的ANY=YES或已知不完整的ALL=NO。
6. 事件阶段与构成：取已明确最远临床阶段，另存unlocalized_event_present；无定位临床阶段且有类型未详事件→STAGE_UNSPECIFIED，否则非临床系统事件→NON_CLINICAL_SYSTEM_EVENT。无事件时OUTPUT_ERROR_ONLY与EVENT_BEYOND_OUTPUT_ERROR均NA；仅未定事件时均UNCLEAR；已识别超输出类型则BEYOND=YES、ONLY=NO，仅输出且无可能改变判断的候选则ONLY=YES、BEYOND=NO，其余按未定影响UNCLEAR。
7. 接收者：支撑行=trial＋接收者组＋路径＋反应域＋值＋证据。任一适用组YES→YES，否则决定性未定→UNCLEAR，否则全NO→NO，无适用组NA；审核后交付不记direct，直接接收分析须从相应路径证据重算。
8. 人工工作：先证明I05工作适用，再判是否测量；同等主要适用干预组不同用VARIABLE_ACROSS_ARMS并列成员。普通咨询时间另存service_process_time，不能因测了时间就判TIME_WORKLOAD；纯研究的研究终点审核也不自动算干预必需工作。
9. 最小支撑：问题—对比表（含目标实体、设计、描述/效果主张、相关性、贡献适用性）、构念—阶段—人群—路径表、逐事件表、接收者表、实施表、资格条件表、live子型和版本/来源覆盖。分母表拆unit、planned_population/opportunities、observed_analyzed_n，禁止不同终点互借。
10. 来源重锁：同版本扩展packet仍可能含更多字段，须保存新SHA/映射并重新阅读全文；pilot旧L-ID仅用于旧packet，不在新packet沿用猜测。三方初判不得互看当前答案，讨论统一brief，最终表与独立输出分开。

## 附录5 边界例（说明规则，不替代扩展packet复编码）

- 独立治疗chatbot可为SERVICE；诊断融合工具仅测输出准确性可为MODEL；界面可用性问题为MODEL；医生辅助后的任务表现为TEAM，不由其对照决定单位。
- NCT06009783前置ChatGPT＋保留标准咨询：#5候选AUGMENTED，#7候选PARTIAL（核心咨询保留但多一段未匹配教育接触）；NCT06013137应用对无对应治疗：#5候选USUAL，#7候选LOW。同任务同内容的人机替代可HIGH，人机身份差异本身是目标对比，不自动降级。
- NCT05816473三个固定模拟场景可BOUNDED；NCT05963802六天完成作业不自动BOUNDED；NCT06009783明确chat logs为OBJECTIVE_USE；NCT06013137仅依据interactions监测为UNCLEAR。
- NCT05231174明确DR目标和眼底参考标签支持EXPLICIT；其原packet未明确病例/眼/预测次数分母单位，不能用535自动补为DERIVABLE，原packet建议NOT_REPORTED。NCT06009783不准确回答审查为PARTIAL，事件timeFrame可支持YES，受审回答集可支持DERIVABLE。
- NCT06002425过程配对可支持描述性改变率但贡献NA；其他可评价对比的HIGH不宣称过程项HIGH。NCT05816473源文含完整results，需读至EOF，实际AE风险人数不得移至模拟分诊候选。

本R3相对R2的窄范围变化见同目录 `STANDARD_v1.5_R3_CHANGES.md`；该表解释变更，不覆盖本文件规则。三方本轮确认的是一般规则，不要求前10条全部标签先达一致；规则确认后，个案分歧可随全部312条使用锁定/扩展packet独立复编码并讨论，例子仅用于发现规则矛盾。若任何一方拒绝实质规则，主持须更新候选版本并重新确认，不能把文件名或沉默当批准。

