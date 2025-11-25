# Test Coverage Sample Project

这是一个用于测试覆盖率与质量分析的示例项目。

## 项目介绍

本项目是一个Python计算器应用，包含完整的测试套件，用于演示测试最佳实践。

## 安装

```bash
pip install -r requirements.txt
pip install -r requirements-test.txt
```

## 运行测试

```bash
# 运行所有测试
pytest

# 运行测试并生成覆盖率报告
pytest --cov=src --cov-report=html

# 运行性能测试
pytest tests/performance/
```

## 技术栈

- Python 3.9+
- pytest（测试框架）
- pytest-cov（覆盖率）
- locust（性能测试）
