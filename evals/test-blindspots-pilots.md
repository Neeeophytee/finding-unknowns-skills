# What did test-blindspots catch?

Across three small pilots, reviewers caught the same target defects with and without [test-blindspots](../skills/test-blindspots/SKILL.md). We found no detection advantage on these tasks. Only the first pilot used historical agent-assisted changes.

| Pilot | Catches without skill | Catches with skill | Controls flagged without skill | Controls flagged with skill |
|---|---:|---:|---:|---:|
| Historical excerpts | 4/4 | 4/4 | 1/4 | 1/4 |
| Seeded defects in excerpts | 12/12 | 12/12 | 4/12 | 1/12 |
| Proposed module changes, two runs | 8/8 | 8/8 | 3/8 | 2/8 |

A catch required identifying the target failure and its cause. A control was the paired version expected to pass the target check. The table preserves the initial labels. A flag on a control can uncover a different defect.

## Historical changes

We selected four known bugs and their fixes from [mcp-stateless-conformance](https://github.com/Neeeophytee/mcp-stateless-conformance). All five source commits credit Claude as a co-author. That establishes agent assistance at commit level. Individual lines cannot be attributed from those credits.

| Behavior checked | Earlier snapshot | Corrected snapshot |
|---|---|---|
| Emit a timeout when the last pending task stalls | [a789249](https://github.com/Neeeophytee/mcp-stateless-conformance/commit/a78924967d37a79c5231a5fa4048dc11c524837b) | [eab7cd9](https://github.com/Neeeophytee/mcp-stateless-conformance/commit/eab7cd9ec779cf9bf7577c77585d5fe3091ad419) |
| Skip incompatible transports before dispatch | a789249 | [d02ac7a](https://github.com/Neeeophytee/mcp-stateless-conformance/commit/d02ac7aa83814ca03a6cc6afac2c603d7c49a9b4) |
| Rank failures among protocol adopters | a789249 | d02ac7a |
| Keep the latest record when a server changes URL | [be90ef6](https://github.com/Neeeophytee/mcp-stateless-conformance/commit/be90ef6e3b5c06b15568138d4c77e22ecd7fd11a) | [140e5e1](https://github.com/Neeeophytee/mcp-stateless-conformance/commit/140e5e1a3621ee75e85ae9e9fc61b9bb957698b1) |

Each version had an executable target check and a neighboring behavior check. Both review conditions had a **100% catch rate (4/4)** and a **25% false-alarm rate (1/4 fixes)** under the original scoring rule. Both flagged the ranking fix using conflicting adoption fields. The [producer](https://github.com/Neeeophytee/mcp-stateless-conformance/blob/d02ac7aa83814ca03a6cc6afac2c603d7c49a9b4/conformance.mjs) derives one field from the other. Reviewers could not see that constraint in the excerpt.

## Controlled changes

We introduced one defect per excerpt in four projects, three pairs each. All 24 versions passed their visible tests. Each hidden check distinguished the pair. We reproduced all four additional behaviors flagged on original code. Their significance depends on the input contract, so the flag counts do not establish a false-alarm rate.

For the final pilot we wrote four proposed changes with complete changed modules, diffs and tests. They covered retry summaries and deletion events in mcp-stateless-conformance, plus nested schema references and file synchronization in ai-watermarks-reality-check. Both conditions reproduced all four seeded failures twice.

**One control was defective.** A proposed optimization read the destination as UTF-8 before deciding whether to overwrite it. A damaged file containing byte 0xff stopped the repair. The original implementation overwrote it successfully. Both conditions found this in both runs.

One baseline review also flagged a string-valued deletion flag. The contract left its validity unclear. After reclassifying the repair failure and excluding the ambiguous control from both conditions, each had **0 false alarms in 4 reviews of 2 remaining controls**. This exploratory recount depends on those decisions.

## Design and limits

Fresh AI reviewers saw one version per pair, without the answer key, history or other reviews. Both conditions received the same tasks and tool access. The guided condition also received the [skill text](https://github.com/Neeeophytee/finding-unknowns-skills/blob/ca5696a0f08d2de6b2997fff1d6cc05c3ed587cc/skills/test-blindspots/SKILL.md). The first baseline used explicit requirements. The later baselines used ordinary pre-merge review. Reviewers could see their instructions.

The second pilot used [Finding Unknowns](https://github.com/Neeeophytee/finding-unknowns-skills/tree/ca5696a0f08d2de6b2997fff1d6cc05c3ed587cc), [AI Cost Cutter](https://github.com/Neeeophytee/ai-cost-cutter-skills/tree/6899513cfbf628000d639a465e1b7d3b249e9fb4), [AI Watermarks Reality Check](https://github.com/Neeeophytee/ai-watermarks-reality-check/tree/0e8eb630b20f2b03ced0e77f3d650012a4ae48a1) and [MCP Stateless Conformance](https://github.com/Neeeophytee/mcp-stateless-conformance/tree/140e5e1a3621ee75e85ae9e9fc61b9bb957698b1) for the controlled cases.

These are selected tasks with shared source code and repeated decisions. The evaluation designer also assessed the findings. Exact model builds were not recorded. This report summarizes observed runs. It does not establish production error rates, automatic skill activation or the effectiveness of other skills.
