# 青少年默认安全设置审计包

[English](README.md) | [中文](README.zh-CN.md)

**把平台已有的安全默认设置做成家长能用的审计清单：按年龄段和平台生成，答完自动出缺口报告。**

![Overview](docs/overview.png)

Snap 和解、90 分钟上限讨论之后，家庭真正要问的是更简单的问题：私密账号、关定位、关陌生人私信，这些设置到底开没开？本包把它变成一次 20 分钟的亲子共同核对。

```mermaid
flowchart LR
  A[年龄段 + 平台] --> B[生成清单]
  B --> C[一起核对]
  C --> D[answers.json]
  D --> E[评分：高风险缺口优先]
```

## 快速开始

```bash
python3 teen_safety_audit.py checklist --age-band 13-15 --platforms snapchat,tiktok
python3 teen_safety_audit.py score --answers sample/answers.json
# Audit result: 5/8 (62%) — 高风险缺口排最前
```

年龄段建议起始上限：10–12 岁 60 分钟，13–15 岁 90 分钟，16–17 岁 120 分钟（一起商量）。

## 包里有什么

- `teen_safety_audit.py` — 清单生成器 + 评分器（标准库零依赖）
- `家长沟通话术.md` — 让它是一次设置核对，而不是搜手机
- `每周复查表.md` — 每周 5 分钟复查表
- `平台设置速查.md` — 每个设置在各平台的位置

## 诚实限制

- 设置名称随 App 更新变化；清单写的是要核对什么，具体菜单以你的 App 版本为准。
- 这是家庭设置辅助工具，不是医疗或法律建议，不含任何绕过限制的方法。
- 不收集个人信息，答案只存在本地 JSON。

测试：`python3 -m unittest discover -s tests`（6 个）。
