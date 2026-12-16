# 数据库 ER 图

基于真实模型（`app/db.py`），字段对应上游 `damianoalves/flask-service`。

```
users
  id          INTEGER  PK
  fullname  String(100) NOT NULL
  username  String(20) NOT NULL
  created_date DATETIME NOT NULL   (FastAPI 版)
```

| 字段 | 类型 | 约束 | 来源 |
| --- | --- | --- | --- |
| fullname | String(100) | NOT NULL | 上游模型 |
| username | String(20) | NOT NULL | 上游模型 |
