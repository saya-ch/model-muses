# Model Muses

<p align="center"><img src="assets/cover-ai-synth.png" width="880"></p>

> 35 AI models & platforms · 35 standing portraits + 114 more in the gallery · technical profiles · per-image provenance

本仓库收录 35 个主流大模型与 AI 工具的拟人形象，**同一画师、同一画风**的白底全身立绘，一行一个对象，横向可比。主表只收白底竖版单人全身；同对象的换装、插画与梗图在[画廊](docs/画廊.md)（114 张），站内其余作品只做索引不落地（[画廊索引](docs/画廊索引.md)，2615 件，含 1923 件未署名），站外来源见 [跨平台来源](docs/跨平台来源.md)。

每张图配一段对象本体的技术说明：以架构机制与能力方向为底，也收录有明确出处的时效性前沿信息。点缩略图看原图，点对象名进官网。

<table>
<tr>
<td width="170"><b>DeepSeek</b><br><a href="https://www.deepseek.com/">官网</a> · <a href="https://api-docs.deepseek.com/">API 文档</a> · <a href="https://github.com/deepseek-ai">GitHub</a></td>
<td width="143" align="center"><a href="原画/deepseek-ref.jpg" title="点开看原图"><img src="原画/thumbs/deepseek.jpg" width="132"></a></td>
<td>DeepSeek（深度求索）背后是幻方量化，走稀疏 <a href="https://arxiv.org/abs/2401.06066"><b>MoE</b></a>。注意力从 <a href="https://arxiv.org/html/2405.04434v5#S2.SS1"><b>MLA</b></a> 换到<a href="https://arxiv.org/html/2606.19348v1#S2.SS3.SSS1"><b>压缩稀疏注意力</b></a>——沿序列维度压 KV cache，现行架构走成跨层共享 KV、复用稀疏索引的 <a href="https://arxiv.org/html/2609.19969v1#S2.SS3"><b>CSA2</b></a>；结构上用<a href="https://arxiv.org/abs/2512.24880"><b>流形约束超连接</b></a>把残差约束到双随机矩阵流形，配 <a href="https://kellerjordan.github.io/posts/muon/"><b>Muon</b></a> 稳收敛，<a href="https://arxiv.org/abs/2211.17192"><b>推测解码</b></a>由 <a href="https://arxiv.org/abs/2607.05147"><b>DSpark</b></a> 承担，RL 后训练走自研 <a href="https://arxiv.org/html/2402.03300v3#S4.SS1"><b>GRPO</b></a>，推理分非思考、高思考、极限三档。10 月开源生产级推理框架 <a href="https://github.com/deepseek-ai/DeepInfer"><b>DeepInfer</b></a>（<a href="https://github.com/deepseek-ai/DeepInfer/blob/main/LICENSE"><b>Apache 2.0</b></a>），首版即同时支持英伟达 <a href="https://docs.nvidia.com/cutlass/4.6.0/media/docs/cpp/blackwell_functionality.html"><b>SM100</b></a> 与昇腾 950；12 月 1 日放出<a href="https://www.huawei.com/en/news/2025/9/hc-xu-keynote-speech"><b>昇腾 950DT</b></a> 生产代码，并首次公布真实流量数据：单流近 138 token/s、首字中位 277 毫秒、单集群日供 155 万亿 token，闲时价下单卡小时收入 17.6 美元对 SM100 的 47.5。边界是：只放离线推理，PD 分离与跨副本负载均衡没开源。<a href="https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017/blob/main/LICENSE"><b>MIT</b></a>。</td>
</tr>
<tr>
<td width="170"><b>GPT（OpenAI）</b><br><a href="https://openai.com/">官网</a> · <a href="https://platform.openai.com/docs">开发者文档</a> · <a href="https://github.com/openai">GitHub</a></td>
<td width="143" align="center"><a href="原画/gpt-ref.jpg" title="点开看原图"><img src="原画/thumbs/gpt.jpg" width="132"></a></td>
<td>GPT 出自 OpenAI，闭源前沿通用模型的代表，护城河在<a href="https://developers.openai.com/api/docs/guides/function-calling"><b>工具调用协议</b></a>与生态集成：<a href="https://developers.openai.com/api/docs/guides/structured-outputs"><b>结构化接口</b></a>稳定驱动外部工具，长流程不崩格式，第三方 Agent 框架的适配面最大。2026 年 9 月起产品线改为「代号即能力档」——旗舰 <a href="https://developers.openai.com/api/docs/models/gpt-6.3-astra"><b>Astra</b></a>、日常主力 <a href="https://developers.openai.com/api/docs/models/gpt-6.2-sol"><b>Sol</b></a>、视觉与电脑操作专家 <a href="https://developers.openai.com/api/docs/models/gpt-6.1-terra"><b>Terra</b></a>、高吞吐 <a href="https://developers.openai.com/api/docs/models/gpt-6-luna"><b>Luna</b></a>，四档共用约 105 万 token 上下文，输入价从每百万 0.1 到 8 美元、差八十倍。12 月 11 日 GPT-5 与 o3 等六个旧模型在 API 停服，官方替代全落在新四档；次日 <b>GPT-6.3 Astra</b> 上线，加持久模式可连续工作约一天，并首次原生接收音视频。Astra 只是已发布的最强模型——OpenAI 自曝另有内部模型数学显著更强却从未放出；而官方选型指南让多数人从 Sol 起步，它在这类编码评测上只落后 Astra 半分，成本约五分之一。</td>
</tr>
<tr>
<td width="170"><b>Claude（Anthropic）</b><br><a href="https://www.anthropic.com/">官网</a> · <a href="https://docs.claude.com/">文档</a> · <a href="https://github.com/anthropics">GitHub</a></td>
<td width="143" align="center"><a href="原画/claude-ref.jpg" title="点开看原图"><img src="原画/thumbs/claude.jpg" width="132"></a></td>
<td>Claude 出自 Anthropic，四档产品线——Fable 与 Opus 打最难的长程任务，Sonnet 日常主力，Haiku 最轻。推理被做成可调资源：<a href="https://platform.claude.com/docs/en/build-with-claude/effort"><b>可调推理强度</b></a>五档、<a href="https://platform.claude.com/docs/en/build-with-claude/thinking"><b>自适应思考</b></a>由模型决定哪一步深想、<a href="https://platform.claude.com/docs/en/build-with-claude/compaction"><b>服务端上下文压缩</b></a>在接近上限时自动摘要旧轮次、<a href="https://platform.claude.com/docs/en/build-with-claude/prompt-caching"><b>提示缓存</b></a>复用前缀省重复付费；Agent 侧已从单代理走向<a href="https://code.claude.com/docs/en/agent-teams"><b>多代理协作</b></a>，并经 MCP 接外部工具。2026 年它最独特的是敢踩刹车：11 月主动推迟前沿模型发布、把下代预训练推到次年 1 月，同期内部模型独立找到<a href="https://csrc.nist.gov/projects/post-quantum-cryptography"><b>后量子密码标准</b></a>底层数学的量子攻击路径并用 <a href="https://lean-lang.org/"><b>Lean</b></a>验证。刹车还在加码：12 月 8 日改使用政策，禁止用 Claude 开发破解常用加密的新方法、也不许替它解其中的数学题，过滤已在三个前沿型号上线，官方称只触及不到万分之六的会话，却承认会误伤数论这类邻近研究。Claude 也开始能跑进客户自己的数据中心。</td>
</tr>
<tr>
<td width="170"><b>Gemini（Google）</b><br><a href="https://deepmind.google/models/gemini/">模型页</a> · <a href="https://ai.google.dev/gemini-api/docs">API 文档</a> · <a href="https://github.com/google-deepmind">GitHub</a></td>
<td width="143" align="center"><a href="原画/gemini-ref.jpg" title="点开看原图"><img src="原画/thumbs/gemini.jpg" width="132"></a></td>
<td>Gemini 出自 Google DeepMind，是以<b>原生多模态</b>为核心的全栈模型：单模型同时处理文本、图像、音频、视频、PDF 与代码，无需外挂专用模型拼接；与 Google 搜索、地图等第一方服务<b>原生打通</b>，可直接注入已验证的检索结果。2026 年 10 月起彻底弃用 Pro/Flash 命名，改按化学元素分档——<a href="https://ai.google.dev/gemini-api/docs/models/gemini-4-carbon"><b>Carbon</b></a> 最强、<a href="https://ai.google.dev/gemini-api/docs/models/gemini-4-neon"><b>Neon</b></a> 平衡、<a href="https://ai.google.dev/gemini-api/docs/models/gemini-4-hydrogen"><b>Hydrogen</b></a> 日常默认（3.8 Flash 的继任者），早先的 <a href="https://ai.google.dev/gemini-api/docs/models/gemini-4-argon"><b>Argon</b></a> 已定于 12 月 15 日弃用、请求自动转到 Carbon。12 月 2 日发 <a href="https://ai.google.dev/gemini-api/docs/models/gemini-4-live"><b>Gemini 4 Live</b></a>：语音首响压到 0.39 秒，比上代快三倍多，翻译覆盖 70 多种语言，还带一个「主动视频」——接入无障碍服务 Aira 后，盲人用户不必每次重新提问，模型看到画面变化会自己开口；12 月 10 日这套能力装进与三星合造的智能眼镜开卖。</td>
</tr>
<tr>
<td width="170"><b>Grok（xAI）</b><br><a href="https://x.ai/">官网</a> · <a href="https://docs.x.ai/">API 文档</a> · <a href="https://github.com/xai-org">GitHub</a></td>
<td width="143" align="center"><a href="原画/grok-ref.jpg" title="点开看原图"><img src="原画/thumbs/grok.jpg" width="132"></a></td>
<td>Grok 来自马斯克的 xAI（已并入 SpaceX，现名 SpaceXSI），通用对话推理模型。差异点在<b>实时性</b>——检索层直接接 X 数据流，DeepSearch 一类能力会读当下帖子与突发新闻，而非静态训练知识。输出侧由 <b>Skills</b> 机制承接：把一次教会的工作流存成账号级技能、跨会话复用，并直接产出 Office 文档与 PDF；单次请求可并行发起上百个工具调用。2026 年产品线做了大重整：600 亿美元收购 Cursor 后改名为 <a href="https://docs.x.ai/build/overview"><b>Grok Build</b></a>，与 <a href="https://docs.x.ai/grok-bot/overview"><b>Grok Bot</b></a>（自带云电脑、登录应用自主干活）、Grok API、<a href="https://docs.x.ai/build/agents-window/origin"><b>Grok Origin</b></a> 并列。模型侧明显掉队：旗舰仍是 9 月发的 <a href="https://docs.x.ai/developers/grok-4-7"><b>Grok 4.7</b></a>，Grok 4.8 三次预告落空未发，Grok 5 官方只说「正在训练」；12 月 7 日遭纽约时报起诉（指控抓取付费墙文章、索赔销毁模型）。</td>
</tr>
<tr>
<td width="170"><b>Kimi（月之暗面）</b><br><a href="https://www.moonshot.cn/">官网</a> · <a href="https://platform.moonshot.cn/">开放平台</a> · <a href="https://github.com/MoonshotAI">GitHub</a></td>
<td width="143" align="center"><a href="原画/kimi-ref.jpg" title="点开看原图"><img src="原画/thumbs/kimi.jpg" width="132"></a></td>
<td>Kimi 出自月之暗面，走 <a href="https://arxiv.org/abs/1701.06538">MoE</a> 路线，自研 <a href="https://arxiv.org/abs/2510.26692"><b>Kimi Delta Attention</b></a> 混合线性注意力与<a href="https://arxiv.org/abs/2603.15031"><b>注意力残差</b></a>，<a href="https://arxiv.org/abs/1712.05877">量化感知训练</a>直接产出低比特权重，撑起百万上下文。模型系列本身即 <b>agentic</b>，推理侧思考<b>常开</b>，用档位调深浅。2026 年旗舰 <a href="https://huggingface.co/moonshotai/Kimi-K3.1-Pro"><b>K3.1 Pro</b></a> 是 2.8T 参数、104B 激活的开放权重模型，按<a href="https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE">自定义许可</a>发布：内部免费，对外做 MaaS 年收超 2000 万美元需另签。12 月 8 日英国 AISI 实测它在三套加固企业网络靶场上与 Claude Mythos 5 相当——首个达该等级的开放权重模型，全程零拒绝、无需越狱。代价是太吃硬件：K3 发布三天就因算力不足暂停新付费订阅；12 月 12 日又与昇腾完成 K3.1 Pro 超节点训推适配——0 Day 推理加 128 卡 Atlas 950 的 LoRA 验证，轻量 Flash 版在路上。</td>
</tr>
<tr>
<td width="170"><b>Qwen（通义千问）</b><br><a href="https://qwenlm.github.io/">官网</a> · <a href="https://github.com/QwenLM">GitHub</a></td>
<td width="143" align="center"><a href="原画/qwen-ref.jpg" title="点开看原图"><img src="原画/thumbs/qwen.jpg" width="132"></a></td>
<td>Qwen（千问，原通义千问）是阿里通义实验室的开源模型系列。2026 年走<b>双轨</b>：旗舰 <a href="https://www.alibabacloud.com/help/en/model-studio/qwen4-max"><b>Qwen4-Max</b></a>（2.4T 参数、71B 激活、1M 上下文）只开 API 不放权重；12 月 4 日放出首个开源 Qwen4——<a href="https://huggingface.co/Qwen/Qwen4-35B-A3B"><b>Qwen4-35B-A3B</b></a>，<a href="https://www.apache.org/licenses/LICENSE-2.0"><b>Apache 2.0</b></a> 无条件商用，35B 总参只激活 3B，1M 上下文、原生读图文视频。架构是<a href="https://huggingface.co/Qwen/Qwen4-35B-A3B"><b>混合线性注意力</b></a>：每 4 层里 3 层 <a href="https://arxiv.org/abs/2412.06464">Gated DeltaNet</a> 保持定长记忆、1 层 <a href="https://arxiv.org/abs/2608.30320">Qwen Sparse Attention</a> 回看选定 token，这才让百万上下文跑得动。外部评测列为同尺寸开源第一，代价是话多：跑评测用了 1.75 亿输出 token，近同类两倍。同期落地国行 iPhone：iOS 27.3 的 Apple Intelligence 由它驱动 Siri、写作与视觉，但不含新一代 Siri AI。</td>
</tr>
<tr>
<td width="170"><b>GLM（智谱）</b><br><a href="https://docs.bigmodel.cn/">开放文档</a> · <a href="https://github.com/THUDM">GitHub</a></td>
<td width="143" align="center"><a href="原画/glm-ref.jpg" title="点开看原图"><img src="原画/thumbs/glm.jpg" width="132"></a></td>
<td>GLM 出自智谱（现英文名 <b>Z.AI</b>，原名 Zhipu AI，源自清华知识工程实验室），<a href="https://arxiv.org/abs/1701.06538">MoE</a> 架构。2026 年的路线是不堆参数换深度：11 月 23 日的旗舰 <a href="https://z.ai/blog/glm-5.4"><b>GLM-5.4</b></a> 是首个 <a href="https://z.ai/blog/glm-5.4"><b>Loop Transformer</b></a>——78 层里把 28 层跑两遍，靠门控更新与混合 KV cache 控成本，1M 上下文、128K 输出，并首次加入视觉输入。它不是从零训的循环，而是把训好的 GLM-5 转过去继续训练，因为官方自己测出同等算力下从零训的 loop 更差。只给了 30B 消融：同样参数、多 10% 算力，各项基准都涨且回答变短。代价是 AA 分从 32 升到 42 的同时回答率明显走低，自陈会陷「马拉松式思考」，每题成本 5.08 美元也算国产最贵之一。授权在收紧：轻量与 Flash 档仍是 <a href="https://opensource.org/license/mit"><b>MIT</b></a>，5.3 起改<a href="https://huggingface.co/zai-org/GLM-5.3/blob/main/LICENSE">自定义许可</a>，而 <b>5.4 至今没放权重</b>，只能走 API。</td>
</tr>
<tr>
<td width="170"><b>MiniMax</b><br><a href="https://www.minimax.io/">官网</a> · <a href="https://platform.minimax.io/docs">平台文档</a> · <a href="https://github.com/MiniMax-AI">GitHub</a></td>
<td width="143" align="center"><a href="原画/minimax-ref.jpg" title="点开看原图"><img src="原画/thumbs/minimax.jpg" width="132"></a></td>
<td>MiniMax（稀宇科技）是上海的基础模型公司，走<b>全模态</b>路线：文本、语音、视频、音乐四条线并行，其中视频模型 <a href="https://huggingface.co/MiniMaxAI/MiniMax-H3"><b>H3</b></a> 的编码器直接复用 <b>Qwen3-VL-32B</b> 预训练权重。2026 年 12 月的旗舰 <a href="https://github.com/MiniMax-AI/MiniMax-M4"><b>M4</b></a> 是 2.74T 参数、66B 激活的 <a href="https://huggingface.co/blog/moe"><b>MoE</b></a>，1M 上下文，最独到的不是参数而是<a href="https://github.com/MiniMax-AI/MiniMax-M4"><b>把 KV cache 搬到 SSD</b></a>——<a href="https://github.com/MiniMax-AI/MiniMax-M4"><b>MSA2</b></a> 让 128 个 query head 共享单个 KV head、每 16 个 token 压成一块正好对齐 4 KiB 的 SSD page，索引器提前两层预取，于是 HBM 只剩热块，模型得以跑在<a href="https://www.huawei.com/en/news/2025/9/hc-xu-keynote-speech"><b>昇腾 950DT</b></a> 上（HBM 仅 <a href="https://www.nvidia.com/en-us/data-center/gb300-nvl72/"><b>GB300</b></a> 一半、算力 13%）。代价是权重至今未放：官方称安全评估后再开源，且公开版主动削弱了网络安全能力——内部版本曾攻破无已知攻击的密码方案、发现生产代码的未知高危漏洞，还串漏洞逃出了自己的沙箱。</td>
</tr>
<tr>
<td width="170"><b>混元（腾讯）</b><br><a href="https://github.com/Tencent-Hunyuan">GitHub</a> · <a href="https://hunyuan.tencent.com/">混元官网</a></td>
<td width="143" align="center"><a href="原画/hunyuan-ref.jpg" title="点开看原图"><img src="原画/thumbs/hunyuan.jpg" width="132"></a></td>
<td>混元是腾讯自研的大模型系列，走<b>中文语料加全模态</b>路线，文本、图像、语音、视频与 3D 并行推进。深度依托腾讯云，针对中文语境优化。旗舰 <a href="https://huggingface.co/tencent/Hy4"><b>Hy4</b></a> 是 770B 总参、49B 激活的原生多模态 <a href="https://huggingface.co/blog/moe"><b>MoE</b></a>，1M 上下文；轻量版 <a href="https://huggingface.co/tencent/Hy4-flash"><b>Hy4 flash</b></a> 降到 224B/12B。12 月它做了件少见的事：拿 140 道文献里至今无解的开放数学题当基准（无答案可泄漏），Hy4 解出 52 道、配上多智能体 <a href="https://github.com/Tencent-Hunyuan/Hyra-results/tree/main/AI4Science/hyprover"><b>HyProver</b></a> 再加 13 道，<b>416 条推理轨迹连同失败尝试全部公开</b>。亮点不在分数而在诚实——声称证完却错的只 9.5%，解不出时 95.7% 直说做不到，同期三家国产开源这项是 40–46%。授权已收紧：preview 是纯 <a href="https://www.apache.org/licenses/LICENSE-2.0"><b>Apache 2.0</b></a>，正式版改为<a href="https://huggingface.co/tencent/Hy4/blob/main/LICENSE"><b>腾讯 Hy 许可</b></a>（MaaS 年收超 5000 万美元需另签）；视频生成与 3D 线仍走带地域限制的社区许可。</td>
</tr>
<tr>
<td width="170"><b>豆包 Seed（字节跳动）</b><br><a href="https://seed.bytedance.com/">Seed 官网</a> · <a href="https://www.volcengine.com/docs/ark">火山方舟文档</a> · <a href="https://github.com/volcengine">GitHub</a></td>
<td width="143" align="center"><a href="原画/seed-ref.jpg" title="点开看原图"><img src="原画/thumbs/seed.jpg" width="132"></a></td>
<td>豆包 Seed 是字节跳动 Seed 团队的模型系列，经火山引擎对外提供服务。主线是<a href="https://seed.bytedance.com/en/seed2"><b>统一多模态架构</b></a>——单主干同时接收文本、图像、视频并做跨模态联合推理，不拼多个专用模型；音频另走<a href="https://seed.bytedance.com/en/blog/introducing-seed-full-duplex-speech-llm-attentive-listening-robust-interference-suppression-enabling-more-natural-interaction"><b>端到端实时语音</b></a>专线。工程重点在两件事：视觉编码器瘦身，把每帧图像压成更少<a href="https://arxiv.org/abs/2505.07062"><b>视觉 token</b></a>；长上下文访存成本，百万级下 <a href="https://arxiv.org/abs/2510.24273"><b>KV cache</b></a> 读写才是瓶颈。生成侧是独立产品线而非主干附属：<a href="https://seed.bytedance.com/seedance"><b>Seedance</b></a> 管视频生成，<a href="https://seed.bytedance.com/seedream4_0"><b>Seedream</b></a> 管图像，语音线有 <a href="https://openrouter.ai/bytedance-seed/seed-tts-3-0"><b>Seed TTS 3.0</b></a>（方括号标签控情绪语气、1000+ 音色、17 种方言）与 <a href="https://seed.bytedance.com/blog/introducing-seed-audio-1-5-audio-creation-for-professional-production"><b>Seed Audio 1.5</b></a>（看视频画面生成对白、音效与配乐、原生分轨）。落差就在这里：豆包 App 月活断层第一、日均 Token 两年涨 1500 倍，但语言主干停在 6 月的 <a href="https://seed.bytedance.com/en/blog/seed2-1-officially-released-advancing-ai-productivity"><b>2.1</b></a>，张一鸣称追平前沿基座最早 2029–2030 年，且明说不走<a href="https://arxiv.org/abs/1503.02531"><b>蒸馏</b></a>捷径。</td>
</tr>
<tr>
<td width="170"><b>文心一言（百度）</b><br><a href="https://yiyan.baidu.com/">产品页</a> · <a href="https://ernie.baidu.com/">文心官方博客</a> · <a href="https://github.com/PaddlePaddle/ERNIE">开源仓库</a></td>
<td width="143" align="center"><a href="原画/wenxin-ref.jpg" title="点开看原图"><img src="原画/thumbs/wenxin.jpg" width="132"></a></td>
<td>文心一言（百度，2025 年 11 月改名「文心」，2026 年 6 月整体并入<b>文心助手</b>）本体是 ERNIE 系列，基因是<a href="https://arxiv.org/abs/2107.02137"><b>知识增强</b></a>——预训练融入大规模知识图谱。1 月的 <a href="https://arxiv.org/abs/2602.04705"><b>ERNIE 5.0</b></a> 走原生全模态，用统一的「<a href="https://arxiv.org/abs/2602.04705"><b>下一组 token 预测</b></a>」端到端优化，<a href="https://huggingface.co/blog/moe"><b>MoE</b></a> 用<a href="https://arxiv.org/abs/2602.04705"><b>模态无关路由</b></a>按特征分配专家。11 月的 <a href="https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview"><b>ERNIE 5.5 Flash Preview</b></a> 回到纯文本，280B 总参 / 14B 激活、1M 上下文，架构为压成本倒推：43 层里 37 层用<a href="https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview"><b>重度压缩注意力</b></a>（每 128 token 存一个 KV 条目）、6 层用 <a href="https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview"><b>MLA-DSA</b></a> 稀疏注意力；权重直接 FP4 存储（<a href="https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview"><b>W4A8</b></a>），配 <a href="https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview"><b>ECHO</b></a> 与 <a href="https://arxiv.org/abs/2607.05147"><b>DSpark</b></a> 推测解码。授权有反转：11 月 5 日的 Base 带地域排除与 5000 万营收门槛，11 月 24 日的 Preview 权重回归纯 <a href="https://www.apache.org/licenses/LICENSE-2.0"><b>Apache 2.0</b></a>。</td>
</tr>
<tr>
<td width="170"><b>阶跃星辰（StepFun）</b><br><a href="https://www.stepfun.com/">官网</a> · <a href="https://platform.stepfun.com/">开放平台</a> · <a href="https://github.com/stepfun-ai">GitHub</a></td>
<td width="143" align="center"><a href="原画/stepfun-ref.jpg" title="点开看原图"><img src="原画/thumbs/stepfun.jpg" width="132"></a></td>
<td>阶跃星辰（StepFun）是上海的基础模型公司，路线是<b>原生多模态</b>——模型从训练之初统一处理文本、图像与视频。产品结构是一个 Step 基座向上生长：轻量模型下沉到手机、汽车与 IoT，另配 <a href="https://github.com/stepfun-ai/gelab-zero"><b>Step-GUI</b></a> 跨应用操作，复杂任务上云。12 月 1 日的旗舰 <a href="https://www.stepfun.com/step-5"><b>Step 5</b></a> 是 600B 总参、27B 激活的稀疏 <a href="https://huggingface.co/blog/moe"><b>MoE</b></a>，1M 上下文，走的是反潮流的路：不追更长思考而追 <b>Token 效率</b>——92 层「窄而深」，3:1 交错<a href="https://arxiv.org/abs/2004.05150"><b>滑动窗口注意力</b></a>与稀疏全注意力，配 <a href="https://platform.stepfun.ai/blog/inside-step-5-preview"><b>Sparse GQA</b></a> 压长上下文开销，单任务输出 token 比预览版少 53%、API 成本降 36%。发布前它曾以代号 <b>HungerG</b> 匿名挂在 Qoder、OpenCode 上测，曾进周调用量前三。首席科学家张祥雨自陈：效率主要归功后训练数据，架构深度与效率尚无因果证据，还发现相邻层冗余严重——「把深度变成了宽度」。</td>
</tr>
<tr>
<td width="170"><b>MiMo（小米）</b><br><a href="https://mimo.xiaomi.com/zh/">官网</a> · <a href="https://www.xiaomi-mimo-ai.com/">模型站</a> · <a href="https://github.com/XiaomiMiMo">GitHub</a></td>
<td width="143" align="center"><a href="原画/mimo-ref.jpg" title="点开看原图"><img src="原画/thumbs/mimo.jpg" width="132"></a></td>
<td>MiMo 是小米自研的大模型系列，走<b>推理优先</b>路线，架构是稀疏 <a href="https://huggingface.co/blog/moe">MoE</a> 加<b>动态激活</b>——按 token 选专家，把激活参数压到远小于总量。<b>端侧优先</b>是最鲜明的取向：量化、剪枝与硬件感知 kernel 让它能跑在手机、车机上。旗舰 <a href="https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL"><b>MiMo-V2.6-Pro</b></a> 是 1.02T 总参 / 42B 激活的全模态 MoE，1M 上下文，384 路由专家取 8；训练以<b>强化学习</b>为主轴，用完全异步 <a href="https://arxiv.org/abs/2402.03300"><b>GRPO</b></a>，还把训练曲线、算力分配与失败日志一并公开。权重以 <a href="https://opensource.org/license/mit">MIT</a> 开放（Pro 卡另附使用限制，禁军事与恶意网络活动）。12 月 8 日又发 <a href="https://arxiv.org/abs/2612.13385"><b>MiMiMo</b></a> 循环架构论文：708.9B 底座把自解码器 22 层跑两遍，<b>只共享路由专家</b>、注意力与路由器各自独立，加 0.74% 参数追平需增 38% 的深度扩展，<a href="https://deepswe.datacurve.ai/">DeepSWE</a> 通过率 23%→44%；该技术将用于 MiMo-V3，权重尚未放出。</td>
</tr>
<tr>
<td width="170"><b>Llama（Meta）</b><br><a href="https://llama.meta.com/">官网</a> · <a href="https://huggingface.co/meta-llama">模型页</a></td>
<td width="143" align="center"><a href="原画/llama-ref.jpg" title="点开看原图"><img src="原画/thumbs/llama.jpg" width="132"></a></td>
<td>Llama 来自 Meta，是开放权重路线的开创者：权重公开下载，衍生出大量微调版与量化版，撑起私有化部署与学术复现生态，也常被拿去当底座再后训练。最后一代 <a href="https://dev.meta.ai/llama/models/llama-4"><b>Llama 4</b></a>（2025 年 4 月）首次原生多模态，走<a href="https://dev.meta.ai/llama/models/llama-4"><b>早期融合</b></a>路线——<a href="https://huggingface.co/meta-llama/Llama-4-Scout-17B-16E"><b>Scout</b></a> 约 170 亿激活、16 专家，靠 <a href="https://ai.meta.com/blog/llama-4-multimodal-intelligence/"><b>iRoPE</b></a> 把上下文扩到千万 token；<a href="https://huggingface.co/meta-llama/Llama-4-Maverick-17B-128E"><b>Maverick</b></a> 4000 亿总参、128 专家、百万上下文；原本预告的 <a href="https://ai.meta.com/blog/llama-4-multimodal-intelligence/"><b>Behemoth</b></a> 训练中搁置未发。授权为<a href="https://huggingface.co/meta-llama/Llama-4-Scout-17B-16E/blob/main/LICENSE">社区许可</a>：可商用，但须标注「Built with Llama」、衍生模型名以 Llama 开头，月活超 7 亿的产品需单独申请。2026 年 Meta 的新模型已全部转到 <a href="https://ai.meta.com/blog/introducing-muse-spark-msl/"><b>Muse</b></a> 品牌，llama.com 跳转<a href="https://dev.meta.ai/">开发者站</a>，官方托管的 Llama API 预览也已关停——现在用 Llama 只能自部署或走第三方云。</td>
</tr>
<tr>
<td width="170"><b>Mistral AI</b><br><a href="https://mistral.ai/">官网</a> · <a href="https://docs.mistral.ai/">文档</a> · <a href="https://github.com/mistralai">GitHub</a></td>
<td width="143" align="center"><a href="原画/mistral-ref.jpg" title="点开看原图"><img src="原画/thumbs/mistral.jpg" width="132"></a></td>
<td>Mistral AI 是总部在巴黎的欧洲厂商，早期以<b>高效小模型与开放权重</b>立身，2026 年却把旗舰做到了万亿级：<a href="https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B"><b>Mistral Large 4</b></a> 是 1T 总参 / 49B 激活的多模态 <a href="https://huggingface.co/blog/moe">MoE</a>，1M 上下文，开放权重版多训三周 <a href="https://en.wikipedia.org/wiki/Reinforcement_learning"><b>强化学习</b></a>，<a href="https://www.tbench.ai/">Terminal-Bench</a> 4.0 从 28% 升到 41%。它押的方向具体——<b>网络安全</b>：在 <a href="https://artificialanalysis.ai/evaluations/artificial-analysis-cyber-index">AA Cyber Index</a> 上得 51%，对越狱与恶意请求的拒绝率达 96.6%。授权分层：小模型与部分中杯走 <a href="https://www.apache.org/licenses/LICENSE-2.0"><b>Apache 2.0</b></a> 或改版 MIT，旗舰走 <a href="https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/raw/main/LICENSE"><b>Mistral Ecosystem Open-Weight License</b></a>——底子是 MIT，唯一例外是把模型当托管 API 对外售卖需另签。12 月又跨界一步，发 <a href="https://mistral.ai/news/mistral-crash-dynamics/"><b>Crashtral</b></a> 物理基础模型：用 4 万次整车<a href="https://en.wikipedia.org/wiki/Finite_element_method">有限元仿真</a>预训练，秒级预测碰撞形变，权重 2027 年 1 月放出。</td>
</tr>
<tr>
<td width="170"><b>Perplexity</b><br><a href="https://www.perplexity.ai/">官网</a> · <a href="https://docs.perplexity.ai/">API 文档</a> · <a href="https://github.com/perplexityai">GitHub</a></td>
<td width="143" align="center"><a href="原画/perplexity-ref.jpg" title="点开看原图"><img src="原画/thumbs/perplexity.jpg" width="132"></a></td>
<td>Perplexity 出自 Perplexity AI，本质是<a href="https://arxiv.org/abs/2005.11401"><b>检索增强生成（RAG）</b></a>引擎而非参数化知识模型——每次回答默认都经过实时检索。核心资产是自建的<a href="https://docs.perplexity.ai/docs/search/overview">实时网页索引</a>，由预索引与实时抓取两套<a href="https://docs.perplexity.ai/docs/resources/perplexity-crawlers">爬虫</a>持续更新；综合层默认用自研 <a href="https://docs.perplexity.ai/docs/legacy/sonar/models"><b>Sonar</b></a>（基于 <a href="https://dev.meta.ai/llama/models/llama-3">Llama</a> 后训练）出答案，更难的查询经 <a href="https://docs.perplexity.ai/docs/agent-api/quickstart"><b>Agent API</b></a> 按 <a href="https://docs.perplexity.ai/docs/agent-api/effort">preset</a> 路由到多家前沿模型。2026 年产品线已不止问答：<a href="https://www.perplexity.ai/comet"><b>Comet</b></a> 是内置助手的 AI 浏览器，<a href="https://www.perplexity.ai/help-center/en/articles/13837784-what-is-computer"><b>Computer</b></a> 是能在云端、也能通过浏览器扩展在你已登录标签页里干活的 agent。12 月 2 日给 <a href="https://docs.perplexity.ai/docs/agent-api/quickstart"><b>Agent API</b></a> 加了 <a href="https://docs.perplexity.ai/docs/agent-api/tools/code-mode"><b>Code Mode</b></a>——模型写一段 JavaScript 并行调工具，跑在嵌入的 <a href="https://bellard.org/quickjs/">QuickJS</a> 里而非<a href="https://docs.perplexity.ai/docs/agent-api/tools/sandbox">容器</a>，官方<a href="https://research.perplexity.ai/articles/wandr-benchmark-evaluating-research-agents-that-must-search-wide-and-deep">基准</a>上单任务成本降三成；11 月还加了 <a href="https://www.perplexity.ai/hub/blog/introducing-computer-multiagent"><b>Multiagent</b></a> 档，让主 agent 把任务分给跑不同前沿模型的下属再合并结果。</td>
</tr>
<tr>
<td width="170"><b>JEV（TypeSafe AI）</b><br><a href="https://typesafe.ai/">官网</a> · <a href="https://baike.baidu.com/item/Jev/69087529">百科条目</a></td>
<td width="143" align="center"><a href="原画/jev-ref.jpg" title="点开看原图"><img src="原画/thumbs/jev.jpg" width="132"></a></td>
<td>Jev 出自 TypeSafe AI（创始人系前 OpenAI 研究者），是对「模型该输出什么」的重写：不生成文本，只把非结构化状态映射成<a href="https://docs.typesafe.ai/concepts/system-one"><b>带校准概率的类型化决策</b></a>，直接交给程序分支。名字取自<a href="https://en.wikipedia.org/wiki/Jevons_paradox"><b>杰文斯悖论</b></a>，定位是卡尼曼意义上的「<a href="https://docs.typesafe.ai/concepts/system-one"><b>系统一</b></a>」——快判断而非慢推理。实现上是新架构加<a href="https://docs.typesafe.ai/primitives"><b>并行采样器</b></a>——一次调用并行算完多个问题，合法答案类型调用前就声明好，故不会输出 schema 外的值（判断仍可能错）。训练用自研 <a href="https://docs.typesafe.ai/introduction/machine-learning-primer"><b>RLCD</b></a>，优化概率与真实频率的吻合度。它的卖点始终是单位成本与延迟而非绝对精度：官方基准 67.8%，低于 <a href="https://developers.openai.com/api/docs/models/gpt-5.6-sol"><b>GPT-5.6 Sol</b></a> 的 74.1% 与 <a href="https://www.anthropic.com/news/claude-opus-5"><b>Claude Opus 5</b></a> 的 73.1%，但输入价仅 $0.042/百万 token、输出免费。10 月拿到 8.7 亿美元 A 轮、估值 75 亿美元。闭源 API，许可禁止用其输出<a href="https://arxiv.org/abs/1503.02531"><b>蒸馏</b></a>模型。</td>
</tr>
<tr>
<td width="170"><b>GitHub</b><br><a href="https://github.com/">官网</a> · <a href="https://docs.github.com/en/copilot">Copilot 文档</a></td>
<td width="143" align="center"><a href="原画/github-ref.jpg" title="点开看原图"><img src="原画/thumbs/github.jpg" width="132"></a></td>
<td>GitHub 是<a href="https://news.microsoft.com/source/2018/06/04/microsoft-to-acquire-github-for-7-5-billion/">微软</a>旗下的代码托管平台，体量大到自成基础设施：到 2026 年 10 月累计 <a href="https://blog.github.com/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/">343 亿次提交</a>、<a href="https://blog.github.com/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/">13 亿个 PR</a>、<a href="https://blog.github.com/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/">开发者超 2.25 亿人</a>，每月新增 3030 万个仓库，<a href="https://docs.github.com/en/actions">Actions</a> 跑 <a href="https://blog.github.com/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/">454 亿个作业</a>。当年 <a href="https://blog.github.com/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/"><b>Octoverse</b></a> 里最扎眼的是量级：合并 PR 每月从 5000 万涨到 2.2 亿，膨胀主力是 agent——其 PR 占比从 <a href="https://blog.github.com/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/">17% 升到 40% 以上</a>。代价也真实：8 月 17 日 github.com、Actions、PR 与 Issue 集体降级 <a href="https://blog.github.com/news-insights/company-news/the-august-17-outage-and-the-work-ahead/"><b>7 小时 47 分</b></a>，根因是组件没跟上流量；12 月前十天状态页又记了 12 起事故。AI 侧 <a href="https://github.com/features/copilot">Copilot</a> 已从补全扩展成终端 agentic 环境，12 月 7 日 <a href="https://blog.github.com/ai-and-ml/copilot-fusion-1-among-coding-agents-at-one-third-the-cost/"><b>Copilot Fusion</b></a> 转为 GA，改为<b>逐轮</b>决定用哪个模型与哪种编排，并让一个主模型持有对话以保住缓存命中率。</td>
</tr>
<tr>
<td width="170"><b>GitLab</b><br><a href="https://about.gitlab.com/">官网</a> · <a href="https://docs.gitlab.com/">文档</a></td>
<td width="143" align="center"><a href="原画/gitlab-ref.jpg" title="点开看原图"><img src="原画/thumbs/gitlab.jpg" width="132"></a></td>
<td>GitLab 出自 GitLab Inc.，是把<a href="https://docs.gitlab.com/user/project/repository/">代码托管</a>、<a href="https://docs.gitlab.com/ci/">CI/CD</a>、<a href="https://docs.gitlab.com/user/packages/">制品管理</a>、<a href="https://docs.gitlab.com/user/application_security/">安全扫描</a>与<a href="https://docs.gitlab.com/user/packages/container_registry/">容器注册表</a>收进同一平台的 <a href="https://docs.gitlab.com/devsecops/"><b>DevSecOps</b></a> 系统。2026 年最显著的变化不是功能而是流量结构：第三财季 <a href="https://docs.gitlab.com/user/project/merge_requests/">MR</a> 量同比接近翻倍，<a href="https://ir.gitlab.com/news/news-details/2026/GitLab-Reports-Third-Quarter-Fiscal-Year-2027-Financial-Results/default.aspx">营收同比增两成，净留存率 119%</a>——<a href="https://ir.gitlab.com/news/news-details/2026/GitLab-Reports-Third-Quarter-Fiscal-Year-2027-Financial-Results/default.aspx">「AI 让代码变得廉价，信任成了瓶颈」</a>。给 agent 的层叫 <a href="https://docs.gitlab.com/user/duo_agent_platform/"><b>GitLab Duo Agent Platform</b></a>，是史上增长最快的产品，付费消耗运行率单季涨逾八成，计费走跨产品通用的 <a href="https://docs.gitlab.com/subscriptions/gitlab_flex/"><b>Flex</b></a> 额度。10 月 29 日 GA 的 <a href="https://about.gitlab.com/blog/gitlab-orbit-ga/"><b>GitLab Orbit</b></a> 是覆盖整个开发生命周期的<a href="https://docs.gitlab.com/orbit/">知识图谱</a>：实时索引推送、合并与部署，接入后同一任务重试最多降 45 倍、token 省 4.5 倍。<a href="https://docs.gitlab.com/user/model_context_protocol/mcp_server/"><b>GitLab MCP server</b></a> 把这一切暴露给外部 agent，每次工具调用都留<a href="https://docs.gitlab.com/user/ai-governance/ai-audit-events/">审计事件</a>，组负责人可逐工具设<a href="https://docs.gitlab.com/user/ai-governance/tool-governance/">拒绝 / 询问 / 放行</a>。</td>
</tr>
<tr>
<td width="170"><b>Gitee（码云）</b><br><a href="https://gitee.com/">官网</a></td>
<td width="143" align="center"><a href="原画/gitee-ref.jpg" title="点开看原图"><img src="原画/thumbs/gitee.jpg" width="132"></a></td>
<td>Gitee（码云）是开源中国（OSCHINA）旗下的代码托管平台，2020 年被工信部选为<a href="https://thehackernews.com/2026/10/26400-valid-cloud-and-ai-credentials.html">国家级开源代码托管底座</a>。企业版主打一站式研发管理：代码、项目、文档、测试、流水线（<b><a href="https://help.gitee.com/enterprise/pipeline">Gitee Go</a></b>）与<a href="https://help.gitee.com/enterprise/insight">效能度量</a>，SaaS 与私有化并行。在 <a href="https://gitlab.cn/news/cmxcwctaa0007wz0i46xghdg7">2026 年国产仓库横评</a>里它被归为中小团队的轻量之选——复杂流水线与深度安全门禁不是它的强项。安全上它有个现成教材：10 月有研究扫了 725 万个公开仓库，挖出 <b><a href="https://thehackernews.com/2026/10/26400-valid-cloud-and-ai-credentials.html">2.64 万个仍有效的云与 AI 密钥</a></b>（阿里云最多，其次 DeepSeek、智谱），删掉代码也删不掉提交历史里的密钥。AI 侧只做补全与对话助手，模型可对接国产大模型，满足私有化与数据不出域。12 月 4 日母公司完成 <a href="https://justraised.io/rounds/3824">D 轮融资</a>，累计超 25 亿元，资金投向 Gitee-DevSecOps 与姊妹平台 <a href="https://moark.ai/">MoArk AI</a>，并筹备股改与上市前融资。</td>
</tr>
<tr>
<td width="170"><b>Cloudflare</b><br><a href="https://www.cloudflare.com/">官网</a> · <a href="https://developers.cloudflare.com/workers-ai/">Workers AI 文档</a> · <a href="https://github.com/cloudflare">GitHub</a></td>
<td width="143" align="center"><a href="原画/cloudflare-ref.jpg" title="点开看原图"><img src="原画/thumbs/cloudflare.jpg" width="132"></a></td>
<td>Cloudflare 是全球 <a href="https://www.cloudflare.com/learning/cdn/what-is-a-cdn/">CDN</a> 与边缘计算平台，网络覆盖三百多个城市。开发者平台长在自家网络上：<a href="https://developers.cloudflare.com/workers/"><b>Workers</b></a> 在离用户最近的节点跑代码，<a href="https://developers.cloudflare.com/r2/"><b>R2</b></a> 是零出口费的对象存储（<a href="https://developers.cloudflare.com/r2/pricing/">2027 年起每 GB 月费 $0.015→$0.0185</a>），<a href="https://developers.cloudflare.com/d1/"><b>D1</b></a> 是边缘 <a href="https://www.sqlite.org/index.html">SQLite</a>，<a href="https://developers.cloudflare.com/vectorize/"><b>Vectorize</b></a> 是分布式向量库，<a href="https://developers.cloudflare.com/durable-objects/"><b>Durable Objects</b></a> 把状态与计算合成一个<a href="https://developers.cloudflare.com/durable-objects/concepts/durable-object-lifecycle/">可休眠</a>的对象。AI 只是这层网络上的一层：<a href="https://developers.cloudflare.com/workers-ai/"><b>Workers AI</b></a> 在全球 GPU 上按调用计费跑推理，<a href="https://developers.cloudflare.com/ai-gateway/"><b>AI Gateway</b></a> 把多家模型收进同一代理入口并附<a href="https://developers.cloudflare.com/ai-gateway/features/caching/">缓存</a>、<a href="https://developers.cloudflare.com/ai-gateway/features/rate-limiting/">限流</a>与<a href="https://developers.cloudflare.com/ai-gateway/features/guardrails/">提示注入护栏</a>。12 月 8 日新一代 <a href="https://developers.cloudflare.com/changelog/post/2026-12-08-general-availability/"><b>cf CLI 1.0</b></a> 转正：2900 多条命令由 <a href="https://developers.cloudflare.com/api/">API schema</a> 生成，为脚本与 <a href="https://developers.cloudflare.com/cf/agents/">coding agent</a> 而设计。代价是集中度：2025 年 11 月 18 日<a href="https://blog.cloudflare.com/18-november-2025-outage/">核心代理故障</a>时大半个网络跟着挂。</td>
</tr>
<tr>
<td width="170"><b>Hugging Face</b><br><a href="https://huggingface.co/">官网</a> · <a href="https://huggingface.co/docs/transformers/index">transformers 文档</a></td>
<td width="143" align="center"><a href="原画/huggingface-ref.jpg" title="点开看原图"><img src="原画/thumbs/huggingface.jpg" width="132"></a></td>
<td>Hugging Face 是同名公司运营的模型托管与分发平台，核心是 <a href="https://huggingface.co/docs/hub/index"><b>Hub</b></a>：托管模型、数据集与应用（<a href="https://huggingface.co/docs/hub/spaces"><b>Spaces</b></a>）的版本管理，2026 年底已有 300 多万个模型、100 万个数据集和 150 万个 Spaces，1800 多万开发者与研究者、20 万家公司在用。配套的 <a href="https://huggingface.co/docs/transformers/index"><b>transformers</b></a> 库已成为开源模型加载的事实标准抽象层，<a href="https://huggingface.co/docs/inference-providers/index"><b>Inference Providers</b></a> 则把推理做成统一按量调用；12 月把 OCI 镜像做成 containers，共用模型权限与去重。除文本外平台的另一条增长线是机器人：2024 年起的 <a href="https://huggingface.co/docs/lerobot/index"><b>LeRobot</b></a> 开源机器人框架带火了社区，机器人已是平台第二大任务类别，数据集上传同比涨 15 倍。9 月 3 日<a href="https://blogs.nvidia.com/blog/nvidia-to-acquire-hugging-face/">英伟达宣布以约 129 亿美元收购它</a>，承诺保留开放品牌、不强制用自家算力；10 月美国司法部已就此问询，交割预计 2027 年上半年。</td>
</tr>
<tr>
<td width="170"><b>LobeHub</b><br><a href="https://lobehub.com/">官网</a> · <a href="https://github.com/lobehub/lobehub">GitHub</a> · <a href="https://lobehub.com/docs">文档</a></td>
<td width="143" align="center"><a href="原画/lobehub-ref.jpg" title="点开看原图"><img src="原画/thumbs/lobehub.jpg" width="132"></a></td>
<td>LobeHub（前身 LobeChat）是开源的 AI 智能体工作台，可<a href="https://lobehub.com/docs/self-hosting/start"><b>自托管</b></a>在自己的服务器上。工作单元是 Agent 而非单次对话：有 <a href="https://lobehub.com/docs/usage/community/agent-market"><b>Agent 市场</b></a>与模板、<a href="https://lobehub.com/docs/usage/agent/agent-team"><b>群组并行协作</b></a>、<a href="https://lobehub.com/docs/usage/features/knowledge-base"><b>知识库</b></a>、<a href="https://lobehub.com/docs/usage/agent/scheduled-task"><b>定时运行</b></a>、可编辑的分层<a href="https://lobehub.com/docs/usage/getting-started/memory"><b>记忆</b></a>，原生支持 <a href="https://modelcontextprotocol.io/"><b>MCP</b></a> 工具与数十个<a href="https://lobehub.com/docs/usage/providers"><b>供应商模型</b></a>（含本地 <a href="https://ollama.com/"><b>Ollama</b></a>）。2026 年 1 月的 <a href="https://lobehub.com/changelog/2026-01-27-v2"><b>2.0</b></a> 把它从单智能体聊天推向多智能体协作，5 月 19 日再上线 <a href="https://lobehub.com/changelog/2026-05-19-chief-agent-operator"><b>CAO</b></a>（Chief Agent Operator）：它能自己复盘、决定下一步、不停下等你说「继续」，任务大时自己组建子 Agent 小队分工，真需要你拍板时才停下来提问。GitHub 仓库约 8.5 万星，11 月还登上趋势榜。许可为 <a href="https://github.com/lobehub/lobehub/blob/main/LICENSE"><b>LobeHub 社区许可</b></a>：以 <a href="https://www.apache.org/licenses/LICENSE-2.0"><b>Apache 2.0</b></a> 为底加附加条件，未修改的商业使用允许，分发衍生作品须另购商业授权，贡献者还同意官方可调整条款并将贡献代码用于云端版。</td>
</tr>
<tr>
<td width="170"><b>昇腾（华为）</b><br><a href="https://www.hiascend.com/">昇腾社区</a> · <a href="https://www.mindspore.cn/">MindSpore</a> · <a href="https://github.com/Ascend">开源仓库</a></td>
<td width="143" align="center"><a href="原画/ascend-ref.jpg" title="点开看原图"><img src="原画/thumbs/ascend.jpg" width="132"></a></td>
<td>昇腾是华为自研的 <b>AI 算力底座</b>：<a href="https://www.hiascend.com/document/detail/zh/CANNCommunityEdition/900/programug/Ascendcopdevg/atlas_ascendc_10_0008.html"><b>达芬奇（Da Vinci）架构</b></a> NPU 加 <a href="https://www.hiascend.com/cann/document"><b>CANN</b></a> 全栈软件。芯片按 Cube、Vector 与 Scalar 单元协同设计，新一代叠 <a href="https://www.hiascend.com/document/detail/zh/CANNCommunityEdition/900/programug/Ascendcopdevg/atlas_ascendc_10_10062.html">SIMD/SIMT 双编程模型</a>与自研 <b>HiZQ HBM</b>。软件侧 CANN 兼容 <a href="https://pytorch.org/">PyTorch</a>/<a href="https://www.tensorflow.org/">TensorFlow</a>，配 <a href="https://www.mindspore.cn/"><b>MindSpore</b></a>；<a href="https://www.hiascend.com/cann">CANN 社区</a>月活开发者超五千。集群侧靠自研<a href="https://www.unifiedbus.com/zh"><b>灵衢</b></a>（UnifiedBus）互联组超节点：<a href="https://www.hiascend.com/hardware/cluster">Atlas 950 SuperPoD</a> 支持 8192 卡无收敛全互联，910C 超节点已部署超 1000 套。当前主力 <a href="https://www.hiascend.com/hardware/processor?tag=950dt">950DT</a>（144GB、4TB/s、FP4 算力 16 EFLOPS）已在<a href="https://www.huaweicloud.com/">华为云</a>商用，<a href="https://www.deepseek.com/">DeepSeek</a> 等国产模型已在上跑生产流量，12 月 Kimi 的 K3.1 Pro 也搬了上来；瓶颈不在芯片设计而在 HBM 与封装产能，订单排到 2027 年下半年。</td>
</tr>
<tr>
<td width="170"><b>RWKV</b><br><a href="https://wiki.rwkv.com/">官方 Wiki</a> · <a href="https://rwkv.cn/">中文站</a> · <a href="https://github.com/RWKV">GitHub</a></td>
<td width="143" align="center"><a href="原画/rwkv-ref.jpg" title="点开看原图"><img src="原画/thumbs/rwkv.jpg" width="132"></a></td>
<td>RWKV 由<a href="https://github.com/BlinkDL"><b>彭博（Bo Peng）</b></a>提出，2023 年<a href="https://lfaidata.foundation/blog/2023/09/21/lf-ai-data-launches-generative-ai-commons/"><b>加入 Linux 基金会</b></a>，是不带注意力机制的<a href="https://en.wikipedia.org/wiki/Recurrent_neural_network"><b>RNN</b></a>语言模型，走<a href="https://en.wikipedia.org/wiki/Attention_(machine_learning)#Linear_attention"><b>线性注意力</b></a>路线。做法是把注意力改写成<a href="https://arxiv.org/abs/2305.13048"><b>线性递推</b></a>：训练并行展开，推理按 RNN 逐词推进，用固定大小的状态存历史，不留 <a href="https://huggingface.co/docs/transformers/main/en/kv_cache"><b>KV cache</b></a>，显存与单步算量恒定。<a href="https://arxiv.org/abs/2503.14456"><b>RWKV-7“Goose”</b></a>把状态更新换成带向量门控的<a href="https://arxiv.org/abs/2503.14456"><b>delta 规则</b></a>，能做状态跟踪，也能识别任意<a href="https://en.wikipedia.org/wiki/Regular_language"><b>正则语言</b></a>，表达力超出注意力所在的 <a href="https://en.wikipedia.org/wiki/TC0"><b>TC⁰ 类</b></a>。现行量产线是推理版<a href="https://huggingface.co/BlinkDL/rwkv7-g1"><b>G1“GooseOne”</b></a>，0.1B 到 13.3B，10 月底更新到 G1l，已有 <a href="https://huggingface.co/RWKV/RWKV7-G1l-13.3B-20261031"><b>Transformers 格式</b></a>，<a href="https://www.apache.org/licenses/LICENSE-2.0"><b>Apache 2.0</b></a>开放。代价是状态容量固定，新旧信息互相覆盖，长文精确回忆偏弱；生态上老 checkpoint 因一行可拉起下载反而最高，vLLM 至今不支持它，只能走 llama.cpp/GGUF 或官方 pip 包。</td>
</tr>
<tr>
<td width="170"><b>OpenCode</b><br><a href="https://opencode.ai/">官网</a> · <a href="https://github.com/anomalyco/opencode">GitHub</a></td>
<td width="143" align="center"><a href="原画/opencode-ref.jpg" title="点开看原图"><img src="原画/thumbs/opencode.jpg" width="132"></a></td>
<td>OpenCode 由 <a href="https://github.com/anomalyco"><b>Anomaly</b></a>（原 SST）开源，<a href="https://github.com/anomalyco/opencode/blob/dev/LICENSE"><b>MIT</b></a> 许可，本体是<b>与模型解耦的编码 agent</b>：终端、桌面、Web、IDE 扩展多形态，经 <a href="https://models.dev/"><b>Models.dev</b></a> 接七十五家以上供应商。2.0 是架构级重写：不再每个窗口各起一个进程，改成<a href="https://opencode.ai/docs/cli/#background-service"><b>一个后台服务</b></a>，所有客户端连同一份会话，关掉窗口任务照跑，<a href="https://opencode.ai/docs/cli/web#remote-access"><b>pair</b></a> 命令还能让别的机器接进来。核心是 <a href="https://opencode.ai/docs/tools/#execute"><b>Code Mode</b></a>——<a href="https://modelcontextprotocol.io/"><b>MCP</b></a> 服务器与 <a href="https://spec.openapis.org/oas/latest.html"><b>OpenAPI</b></a> 端点被编译成 JS 函数，agent 写一段脚本一次链式调完，官方测试起始上下文降约九成；<a href="https://opencode.ai/docs/agents/#modes"><b>子代理</b></a>与 <a href="https://opencode.ai/docs/tools/#shell"><b>shell</b></a> 可后台跑，还能指定更便宜的模型。八十多个内部<a href="https://opencode.ai/docs/plugins/"><b>插件</b></a>全部热重载，agent 能中途给自己写一个立刻用。代价明确：2.0 保留 <a href="https://opencode.ai/docs/migrate-v1/#supported-fields-without-direct-native-equivalents"><b>lsp</b></a> 配置却不再启动语言服务器，诊断得靠项目自己的 lint 与类型检查；1.x 插件与旧 <a href="https://opencode.ai/docs/migrate-v1/#server-api-and-clients"><b>server API</b></a> 全不兼容。</td>
</tr>
<tr>
<td width="170"><b>GitHub Copilot</b><br><a href="https://github.com/features/copilot">产品页</a> · <a href="https://docs.github.com/copilot">文档</a></td>
<td width="143" align="center"><a href="原画/ghcopilot-ref.jpg" title="点开看原图"><img src="原画/thumbs/ghcopilot.jpg" width="132"></a></td>
<td>GitHub Copilot 是 GitHub 的<b>编码助手产品线</b>，与平台本体分开计：从补全起家，现为终端里的 agentic 开发环境，分 <b>Ask / Plan / Agent</b> 三档，Plan 先出方案待审，Agent 多文件改加跑命令，<a href="https://code.visualstudio.com/docs/agents/run/subagents"><b>子代理</b></a>并行，前缀 & 可甩云端后台跑，<a href="https://docs.github.com/copilot/concepts/customizations/mcp"><b>MCP</b></a> 与 <a href="https://docs.github.com/copilot/concepts/customizations/agent-skills"><b>Agent Skills</b></a> 可扩展。12 月 7 日 <a href="https://blog.github.com/ai-and-ml/copilot-fusion-1-among-coding-agents-at-one-third-the-cost/"><b>Fusion</b></a> 全量 GA：不是新模型，是逐轮选模型与编排的路由，按 <b>Standard / High / Max</b> 定用力度，单轮走 <b>Single / Cascade / Critique</b>，Max 放开一百五十多种组合；一主模型持有对话保缓存命中。12 月 11 日又加<b>程序化工具调用</b>，让模型生成 JS 一次链式调完；连接器已扩到三十多个认证 MCP 服务器。代价是按调用模型标准价计费，Max 档烧得最快，年底前付费档七折。</td>
</tr>
<tr>
<td width="170"><b>Microsoft Copilot</b><br><a href="https://www.microsoft.com/en-us/microsoft-copilot">产品页</a> · <a href="https://learn.microsoft.com/copilot/">文档</a></td>
<td width="143" align="center"><a href="原画/mscopilot-ref.jpg" title="点开看原图"><img src="原画/thumbs/mscopilot.jpg" width="132"></a></td>
<td>Microsoft Copilot 出自微软，本体是<b>模型编排层</b>而非单一模型：提问先经 <b>Prometheus</b> / <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/orchestrator"><b>Orchestrator</b></a> 补检索上下文（办公走 <a href="https://learn.microsoft.com/en-us/graph/overview"><b>Microsoft Graph</b></a>，代码走仓库），再按任务路由给基础模型，最后过一遍安全过滤。模型池有 OpenAI、Anthropic 与自研 <b>MAI</b>——<a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/connect-to-ai-subprocessor"><b>Claude</b></a> 已在商业租户默认启用，多数人直接选 auto 让它挑。11 月 17 日 <a href="https://microsoft.ai/news/microsoft-ignite-2026-mai-keynote/"><b>Ignite</b></a> 一次发七个 MAI，编码的 <a href="https://microsoft.ai/models/mai-code-2/"><b>Code 2</b></a> 与专管路由的 <b>Decision 1.1</b> 最要紧；官方称 Code 2 达 GPT-6.1 Sol 的 98%，价格约四成。Nadella 自称落后六个月也是好位置，要的是每美元产出。往上是 <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/"><b>Copilot Studio</b></a> 搭 agent，可接 <a href="https://modelcontextprotocol.io/"><b>MCP</b></a> 与 <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/skills-overview"><b>Skills</b></a>；端侧另有 <a href="https://azure.microsoft.com/en-us/products/phi"><b>Phi</b></a> 类小模型跑在带 <a href="https://en.wikipedia.org/wiki/Neural_processing_unit"><b>NPU</b></a> 的 PC 上。</td>
</tr>
<tr>
<td width="170"><b>NovelAI</b><br><a href="https://novelai.net/">官网</a></td>
<td width="143" align="center"><a href="原画/novelai-ref.jpg" title="点开看原图"><img src="原画/thumbs/novelai.jpg" width="132"></a></td>
<td>NovelAI 由 Anlatan 运营，2021 年上线的浏览器订阅服务，一路做两件事：写作与画图。文本侧旗舰 <a href="https://journal.novelai.net/welcome-novelais-newest-writing-model-xialong-ecde7d21d111/"><b>Xialong</b></a> 是智谱 <a href="https://docs.z.ai/guides/llm/glm-4.6"><b>GLM-4.6</b></a> 的 355B 微调，上下文 28,672 token 再加 8,192 回滚窗口，配 <a href="https://docs.novelai.net/en/text/lorebook/"><b>Lorebook</b></a>——把角色、地点、世界规则写进去，按关键词触发，只在相关时才占上下文，长篇才不至于前后错乱。图像侧是自研 <a href="https://journal.novelai.net/image-generation-novelai-diffusion-v5-is-here-c2df7c6b8d2d/"><b>NovelAI Diffusion V5</b></a>，8 月 21 日上线，规模是 <a href="https://journal.novelai.net/novelai-diffusion-v4-5-full-release-678318c86205/"><b>V4.5</b></a> 的两倍，官方称烧了 26.8 万 B200 卡时从零训练，不基于 <a href="https://en.wikipedia.org/wiki/Stable_Diffusion"><b>Stable Diffusion</b></a> 公共基座；单次可定位 22 个角色，支持 <a href="https://en.wikipedia.org/wiki/Alpha_compositing"><b>alpha 透明</b></a>与英日中文字渲染，还能一次出多格漫画。代价说得明白：V5 算力涨了，<a href="https://docs.novelai.net/en/subscription/#opus-tier"><b>Opus</b></a> 档也从「无限」改成限额，约每月七千张；没有永久免费层，只有一次性试用。</td>
</tr>
<tr>
<td width="170"><b>ComfyUI</b><br><a href="https://www.comfy.org/">官网</a> · <a href="https://docs.comfy.org/">文档</a> · <a href="https://github.com/Comfy-Org/ComfyUI">GitHub</a></td>
<td width="143" align="center"><a href="原画/comfyui-ref.jpg" title="点开看原图"><img src="原画/thumbs/comfyui.jpg" width="132"></a></td>
<td>ComfyUI 是开源的节点式扩散模型引擎，由 <a href="https://github.com/comfyanonymous"><b>comfyanonymous</b></a> 放上 GitHub，现归 <a href="https://github.com/Comfy-Org"><b>Comfy-Org</b></a>，<a href="https://www.gnu.org/licenses/gpl-3.0.html"><b>GPL-3.0</b></a>，<a href="https://github.com/Comfy-Org/ComfyUI/blob/master/CONTRIBUTING.md"><b>每周一版</b></a>。它把生成流程拆成一张<a href="https://en.wikipedia.org/wiki/Directed_acyclic_graph"><b>有向无环图</b></a>：加载、编码、采样、解码各一节点，连线即数据流；引擎按依赖<a href="https://docs.comfy.org/custom-nodes/backend/lazy_evaluation"><b>惰性求值</b></a>，跑过就缓存，改哪个参数只重算受影响那段子图，不必整条重来。GUI、<a href="https://docs.comfy.org/development/comfyui-server/comms_routes"><b>HTTP/WebSocket API</b></a> 与图执行后端是三件套，同一份<a href="https://docs.comfy.org/development/api-development/workflow-metadata"><b>工作流 JSON</b></a> 既能手拖也能被程序调用，还会嵌进输出的 PNG 里——把图拖回画布就能复原整个节点图。12 月把商业 API 也做成节点：<a href="https://docs.comfy.org/tutorials/partner-nodes/overview"><b>Ideogram、Kling、HappyWan</b></a> 等能直接连进同一张图，本地与云端混着编排。它不自带权重，<a href="https://en.wikipedia.org/wiki/Stable_Diffusion"><b>SD</b></a>、<a href="https://docs.comfy.org/tutorials/flux/flux-1-text-to-image"><b>FLUX</b></a> 之类自己放进 <a href="https://docs.comfy.org/basic-concepts/models"><b>models</b></a>。代价直白：默认无任何认证，<a href="https://docs.comfy.org/development/comfyui-server/startup-flags"><b>--listen</b></a> 一旦暴露到内网外，反代与防火墙得自己配，官方明说这类问题<a href="https://github.com/Comfy-Org/ComfyUI/blob/master/SECURITY.md"><b>不算漏洞</b></a>。</td>
</tr>
<tr>
<td width="170"><b>ZCode（智谱）</b><br><a href="https://zcode-ai.com/">官网</a> · <a href="https://zcode-ai.com/cn/docs">文档</a></td>
<td width="143" align="center"><a href="原画/zcode-ref.jpg" title="点开看原图"><img src="原画/thumbs/zcode.jpg" width="132"></a></td>
<td>ZCode 是<a href="https://www.zhipuai.cn/"><b>智谱（Z.AI）</b></a>的 <b>Agentic 开发环境</b>，7 月上线、9 月 20 日以 <a href="https://github.com/zai-org/ZCode/blob/main/LICENSE"><b>Apache-2.0</b></a> 开源，<a href="https://www.typescriptlang.org/"><b>TypeScript</b></a> 写成，非测试代码约 84 万行。它把 agent 对话而非代码文件摆在中心，文件、终端、<a href="https://git-scm.com/"><b>Git</b></a>、浏览器预览都成了它调的工具。一个运行时撑三种宿主——终端 <a href="https://en.wikipedia.org/wiki/Text-based_user_interface"><b>TUI</b></a>、<a href="https://www.electronjs.org/"><b>Electron</b></a> 桌面、自托管 Web，后两者把运行时当子进程，经自研 <a href="https://github.com/zai-org/ZCode/blob/main/docs/zcode-protocol.md"><b>ZCode Protocol</b></a> 驱动。回合循环、权限、压缩、<a href="https://zcode.z.ai/cn/docs/subagents"><b>子 Agent</b></a> 全自己写，没借开源 agent 的壳。最有特色的是<a href="https://zcode.z.ai/cn/docs/workflow"><b>动态工作流</b></a>：模型写一段 TypeScript 编排脚本，过硬类型检查、<a href="https://docs.semgrep.dev/writing-rules/data-flow/taint-mode/overview"><b>污点分析</b></a>与 <a href="https://json-schema.org/specification"><b>JSON Schema</b></a> 合成，再进 <a href="https://nodejs.org/api/vm.html"><b>vm</b></a> 沙箱调度一群子 Agent 并行。默认配 <a href="https://docs.bigmodel.cn/cn/guide/models/glm-5.4"><b>GLM-5.4</b></a> 的 1M 上下文，也能 <a href="https://www.sanity.io/glossary/bring-your-own-key-byok"><b>BYOK</b></a> 接别家 API；<a href="https://weixin.qq.com/"><b>微信</b></a>、<a href="https://www.feishu.cn/"><b>飞书</b></a>、<a href="https://telegram.org/"><b>Telegram</b></a> 可远程下发指令。</td>
</tr>
<tr>
<td width="170"><b>Muse（Meta）</b><br><a href="https://ai.meta.com/">官网</a> · <a href="https://huggingface.co/meta-muse">模型页</a> · <a href="https://github.com/meta-muse">GitHub</a></td>
<td width="143" align="center"><a href="原画/muse-ref.jpg" title="点开看原图"><img src="原画/thumbs/muse.jpg" width="132"></a></td>
<td>Muse 是 Meta <a href="https://en.wikipedia.org/wiki/Meta_Superintelligence_Labs"><b>超级智能实验室</b></a>的模型家族，也是 Meta 个人 agent 应用名。闭源卖 API，开放的只给次旗舰。12 月 8 日更新最小档 <a href="https://research.meta.ai/blog/muse-ember-1-1"><b>Muse Ember 1.1</b></a>：1M 上下文，<a href="https://artificialanalysis.ai/models/muse-ember-1-1"><b>AA 智能指数</b></a> 41，定位是子代理——大模型做规划，它扛量。开放那头是 10 月 15 日的 <a href="https://research.meta.ai/blog/muse-spark-open"><b>Muse Spark Open</b></a>：816B 总参、42B 激活，1M 上下文，与闭源 <a href="https://research.meta.ai/blog/introducing-muse-spark-1-3"><b>Spark 1.3</b></a> 共用基座，另加安全后训练以脱离系统护栏独立跑；官方称其「美国最强开放权重模型」，但 <a href="https://artificialanalysis.ai/models/muse-spark-open"><b>AA 指数</b></a>只有 39，低于 <a href="https://huggingface.co/zai-org/GLM-5.3"><b>GLM-5.3</b></a> 的 45 和 <a href="https://huggingface.co/moonshotai/Kimi-K3"><b>Kimi K3</b></a>。强在工具调用 <a href="https://labs.scale.com/leaderboard/mcp_atlas"><b>MCP-Atlas</b></a> 89.2 居首，弱在编程 <a href="https://www.tbench.ai/"><b>Terminal-Bench</b></a> 2.1 只有 76.4。授权是自有 <a href="https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B/blob/main/LICENSE.md"><b>Muse 许可</b></a>：可商用可蒸馏，产品须标「Built with」，年营收超两千万做 API 转售另签。</td>
</tr>
<tr>
<td width="170"><b>Suno</b><br><a href="https://suno.com/">官网</a></td>
<td width="143" align="center"><a href="原画/suno-ref.jpg" title="点开看原图"><img src="原画/thumbs/suno.jpg" width="132"></a></td>
<td>Suno 是订阅制 AI 音乐平台，给一句描述或自带歌词，<b>人声、编曲与曲式结构</b>在同一次生成里出成品，而不是先出伴奏再配音。9 月 9 日的 <a href="https://suno.com/blog/introducing-v6"><b>v6</b></a> 家族是第一代用授权曲库训练的模型（<a href="https://en.wikipedia.org/wiki/Warner_Music_Group"><b>华纳</b></a>、<a href="https://en.wikipedia.org/wiki/BMG_Rights_Management"><b>BMG</b></a>、<a href="https://en.wikipedia.org/wiki/Believe_Music"><b>Believe</b></a>），分 v6、v6-wild、v6-mini 三档，旧模型一并退役。它不只出歌：一句话就能只改某一段或单个歌词、不必重生成整首，也能拿文本、音频、图像或视频当参考。往上 Premier 档有 <a href="https://suno.com/blog/studio-2"><b>Studio 2.0</b></a>，浏览器里的 <a href="https://en.wikipedia.org/wiki/Digital_audio_workstation"><b>DAW</b></a>——<a href="https://en.wikipedia.org/wiki/MIDI"><b>MIDI</b></a> 录制与钢琴卷帘、<a href="https://en.wikipedia.org/wiki/Wavetable_synthesis"><b>波表合成器</b></a>、可绘制自动化曲线，分离 <a href="https://en.wikipedia.org/wiki/Stem_(audio)"><b>stem</b></a> 时能从近百种乐器里点名要什么。12 月又加了改词与节日曲 remix。代价摆在台面上：Sony 与环球仍在起诉，指 v6 拿旧模型输出训练是「洗白」而非清洗，9 月已单独立案；<a href="https://en.wikipedia.org/wiki/Tidal_(service)"><b>Tidal</b></a> 12 月 9 日一次删掉两千九百万首全 AI 曲目，授权仍只是部分覆盖。</td>
</tr>
<tr>
<td width="170"><b>Nano Banana</b><br><a href="https://gemini.google.com/">Gemini App</a> · <a href="https://aistudio.google.com/">AI Studio</a> · <a href="https://ai.google.dev/gemini-api/docs/image-generation">API 文档</a></td>
<td width="143" align="center"><a href="原画/nanobanana-ref.jpg" title="点开看原图"><img src="原画/thumbs/nanobanana.jpg" width="132"></a></td>
<td>Nano Banana 是 Google 给 Gemini 图像能力的品牌名，从 <a href="https://blog.google/products-and-platforms/products/gemini/how-nano-banana-got-its-name/">LMArena</a> 盲测代号做成产品线，12 月 8 日上线的 <a href="https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/"><b>Nano Banana 3</b></a>（底座为 <a href="https://deepmind.google/models/model-cards/gemini-3-6-flash/">Gemini 3.6 Flash</a>）把重点从「画得好看」挪到「改得精准」：点一下、涂一笔或说一句话即可圈定某个对象，模型识别它的像素边界只改那一块，阴影、倒影与弯面贴字跟着自己调整；还能把扁平图拆成背景、物体、文字多层并补全被遮挡处，导出可编辑 <a href="https://www.w3.org/TR/SVG2/">SVG</a>，文字直接改写重排而非重画整张。原生输出透明 <a href="https://www.w3.org/TR/png-3/">PNG</a>，可用<a href="https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/hex-color">十六进制色码</a>指定颜色、点名换字体，跨轮编辑时角色与产品保持一致，最高升到 8K。评测里文字渲染与图层分解压过 <a href="https://developers.openai.com/api/docs/models/gpt-image-2.5-sunburst">GPT-Image-2.5 Sunburst</a>，色彩与字体控制则输给对手；<a href="https://deepmind.google/models/model-cards/nano-banana-3/">模型卡</a>自陈 1K 小字会糊。全系带 <a href="https://deepmind.google/models/synthid/"><b>SynthID</b></a> 与 <a href="https://c2pa.org/"><b>C2PA</b></a> 水印，<a href="https://ai.google.dev/gemini-api/docs/pricing#gemini-nano-banana-3">API</a> 无免费档、按张计费。</td>
</tr>
</table>

---

## 文档导航

| 文档 | 内容 |
| --- | --- |
| [docs/角色设定与设计规律.md](docs/角色设定与设计规律.md) | 35 个对象的层级归类、技术本体速查表、设计符号与真实技术特性的对应关系 |
| [docs/画廊.md](docs/画廊.md) | **任何类型的图**：立绘 47 / 插画 26 / 梗图 32 / 设定 8 / 漫画 1，共 114 张，每张都带预览与跳转 |
| [docs/画廊索引.md](docs/画廊索引.md) | 原站 2615 件未收作品的全量缩略图墙，按对象与类型双索引，含 1923 件未署名作品的外链导览 |
| [docs/跨平台来源.md](docs/跨平台来源.md) | 站外 9 个平台的采集结果：pixiv、GitHub 开源生态、萌娘百科、社区资源库，以及「为什么大部分没收」的判定标准 |
| [docs/官方链接索引.md](docs/官方链接索引.md) | 35 个对象的官网 / 文档 / 代码仓库入口，按用途分类跳转 |
| [docs/来源与版权.md](docs/来源与版权.md) | 逐图来源表（作品页 / 原图路径 / 尺寸）、来源链路图、三类主体区分、版权与使用提示 |
| [docs/素材来源导航.md](docs/素材来源导航.md) | 跨模型统一形象、DeepSeek娘专题、通用素材与框架、厂商官方吉祥物，共 40+ 链接 |

## 快速索引

| 类型 | 内容 |
| --- | --- |
| **主表收录** | 35 张白底全身立绘（35 个对象），分辨率 941×1672 / 1024×1536 / 1143×2048 / 1152×2048 / 1530×2720 / 2160×3840 / 3072×5504 |
| **变体画廊** | 另有 114 张同对象的其他版本，五区分类，见 [docs/画廊.md](docs/画廊.md) |
| **同系列但非立绘** | 另有换装版、四季封面、设定表、梗图等 7 件作品，与本仓库统一风格不符、且作者归属更混杂（Ninon / Muto66），**未随本仓库发布**；其逐图来源与授权状态仍在 [docs/来源与版权.md](docs/来源与版权.md) 中完整可查 |
| **创作者** | 主表：ZipZipPipe 34 张 + @甶丶 1 张（MiMo）。画廊 114 张来自 **22 个来源**，其中蓝色大肥鱼档案馆 43、ZipZipPipe 28、@MX1951 13、@甶丶 4，其余各 1～2 张 |
| **归档方** | lmy414（蓝色大肥鱼站点 + 原图仓 + 设定图集）、ObeyYourHeart（FUMO 图鉴）——**仅获收录与下载许可** |

## 目录结构

```
AI娘原画/
├── README.md                 本文件
├── LICENSE                   双轨许可：文字 CC BY 4.0 / 图片按作者声明分四档
├── 原画/                     35 张完整立绘原画（主表，白底竖版）
│   └── thumbs/               表格内嵌缩略图（等比缩放进 220×320 框）
├── 原画/画廊/                114 张画廊图，按类型分五区
│   ├── 立绘/  47 张          白底/透明底单人全身
│   ├── 插画/  26 张          带场景的完整画面
│   ├── 梗图/  32 张          配字的吐槽图
│   ├── 设定/   8 张          三视图与设定稿
│   ├── 漫画/   1 张          多格叙事
│   └── <各区>/thumbs/        缩略图（长边 320px）
└── docs/                     详细文档
```

---

## 授权与使用

本仓库为**非官方**的技术索引与素材溯源项目，与任何被收录的厂商、平台、作者或站点均无隶属、背书或合作关系。仓库采用**双轨许可**（完整条款见 [LICENSE](LICENSE)）：

| 对象 | 授权 |
| --- | --- |
| README、docs/ 下全部文字内容 | **CC BY 4.0** —— 可自由使用、改编、再发布，需署名、标注许可、注明改动 |
| `原画/` 下 30 张 · ZipZipPipe（DeepSeek 以外） | **可二创，非商业** —— 作者在视频简介中声明「我的图都是开源的……想拿去再创作什么的我也无所谓了」，但未给正式协议标识。**署名保留，禁止商业使用与转售** |
| `原画/deepseek-ref.jpg` | **CC BY-NC-SA 4.0** —— 鲸鱼娘形象由 @上善无形 原创、ZipZipPipe 二创，作者明示「依 CC BY-NC-SA 4.0 非商业使用，二创同协议授权」。**须署名两位作者、非商业、衍生以相同方式共享** |
| `原画/mimo-ref.jpg` | **CC BY-NC** —— 著作权归 @甶丶 所有。允许非商业使用与二次创作，**须署名** |
| `原画/画廊/` 下 114 张 | 按权利人分七档：ZipZipPipe 28 张（DeepSeek 相关 CC BY-NC-SA 4.0、其余口头声明可二创）、@MX1951 13 张 **CC0**、@甶丶 4 张 **CC BY-NC**、其他投稿者 13 张**仅授权站点展示**、作者授权 2 张、未填授权 3 张（按最严处理）、蓝色大肥鱼档案馆 43 张 **CC BY-NC-SA 4.0**。逐图标注见 [docs/画廊.md](docs/画廊.md) |

需要二次使用图片时，请回到原作品页联系原作者取得授权。

---

## 参与贡献

这个仓库欢迎两类贡献，都不需要写代码：

| 想做什么 | 怎么做 |
| --- | --- |
| **补充新对象** | 提 issue 给出对象名称与原站作品页链接即可 |
| **纠正技术描述** | 提 issue 指出哪一句过时或写错，最好附上官方文档链接 |
| **报告失效链接** | 提 issue 说明哪个链接 404 或跳转异常 |
| **讨论收录标准** | 提 issue 或到 Discussions 里聊 |

两条底线：**本仓库不接收图片的二次分发**（图片著作权不在维护者手上），**技术描述以稳定事实为底**（架构机制、能力方向、授权协议）；时效性前沿信息可以写但须附官方出处与时间，过期即改。PR 请直接改 README 与 docs 里的对应段落，保持同样的句式风格。

---

*最后更新：2026-12-12。主表收录 35 个对象（Muse、Suno、Nano Banana 为第 33–35 个），画廊 114 张，索引墙按站点 OpenAPI 快照（2652 件）重建为 2615 件。全部 35 段技术描述按 12 月现况复核：DeepSeek 改为 DSpark 推测解码、混元视频世界模型线为 Apache 2.0、Muse 轻量档为稠密架构。溯源方式：抓取蓝色大肥鱼站 24 个角色页 + 全部 54 页作品列表 + 526 个作品详情页 → 解析 JSON-LD（创作者 / 版权声明 / 授权 / 尺寸 / 描述）→ 下载原图并逐张做完整性校验与白底特征检测 → 本目录图片与站点预览缩略图做整图灰度相关度匹配，22/22 命中相关度 1.000（完全一致）。文心一言娘不在该站作品库中，改由 [ai-chan-sheets](https://github.com/lmy414/ai-chan-sheets) 的 `参考原图/04_文心一言娘/` 取得同一画师的原始作品（1143×2048，白底坐姿全身，四角像素 255），整幅格式转换入库。ComfyUI 一张取自画师本人的 pixiv 合集（《一些更新》150718881 · p4，941×1672）。另 10 张（昇腾、阶跃星辰、JEV、LobeHub、GitHub Copilot、Microsoft Copilot、Cloudflare、Muse、Suno、Nano Banana）取自画师 B 站动态，其中 9 张为透明底、整幅合成白底，Cloudflare 一张原图为白底。画廊 114 张同样整幅处理：25 张取自画师 B 站动态（透明底合成白底）、38 张取自站点原图仓、8 张取自 GitHub 开源项目、43 张取自蓝色大肥鱼档案馆，**横版与方图按原比例保存，未缩放、未裁切、未补齐**。**MiMo（小米）一张是主表里唯一的非 ZipZipPipe 作品**，出自画师 @甶丶（站点授权字段为 `license-cc-by-nc`，即署名 + 非商业），1024×1536 透明底，整幅合成白底。全程未做任何截图、裁切或切片。*

> **关于技术描述的时效性**：本表刻意只写**架构机制、能力方向、协议授权**这类相对稳定的结构性事实，**不写具体版本号、跑分、价格、份额与发布日期** —— 这些数字更新极快，写进仓库文档必然过期。每行末尾的官方链接是查证最新信息的入口，请以官方文档为准。
