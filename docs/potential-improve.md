# 目前可能优化的地方

## 基于现有实现的
现有的实现在`debug-branch` 这个分支上，主要的文件是`llm-agent`
### Memory
- [ ] 加入基于向量查询的memory, 每次带入的上下文是挑选过的内容，而不是将简单的之前的history全部带入

## tools输出解析
- [ ] 目前的实现观察下来 有部分gradle运行的结果没有被解析出来，需要进一步的解析出有用的信息，这样可以使得下次迭代结果更精准

### Context
- [ ] 优化单次测试生成时带入的context，目前传入的内容是全部的history + 单个文件的所有信息，可以考虑再加入文件目录信息以及一些架构方面的信息

### Test Cases
- [ ] 加入更多的测试用例的上下文，目前的实现只能保证生成出的测试是可用

## langchain替换
- [ ] 使用function calling代替langchain，节省token使用，让结果更加结构化

## prompt
- [ ] 可以尝试使用更加复杂的prompt，让gpt更清楚目的 (参考[这篇文章](2303.07839.pdf)))


## 别人实现的 （目前还没有仔细研究过）

- [ ] [一个使用chatgpt生成java单测的maven框架](https://github.com/ZJU-ACES-ISE/chatunitest-maven-plugin)
- [ ] [autodev fengda实现的基于idea半自动的代码生成插件](https://github.com/unit-mesh/auto-dev)