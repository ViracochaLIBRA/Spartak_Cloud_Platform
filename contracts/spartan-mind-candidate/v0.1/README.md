# Spartan.Mind Candidate Contract Package v0.1

Это synthetic-only пакет контрактов для `ASN-0026.2`.

Он определяет вход и результат локального `Spartan.Mind` Candidate. Пакет не разрешает Firebase-доступ, deployment, production-data access, reprocessing сессий, внешнюю передачу или изменение runtime-интеграции.

## Правила

- Все fixtures синтетические и детерминированные.
- `F-001`--`F-010` покрывают утверждённые поведения Candidate.
- `signalQuality` является явным исходным значением от `0` до `1` и не выводится из другого поля.
- Context хранится отдельно и в v0.1 не влияет на математику.
- Invalid и interrupted входы остаются только в истории. Они не создают baseline, `LIBRA-X Structural Conformity` или `LIBRA-X Scenario Effect`.

## Проверка

```text
python contracts/spartan-mind-candidate/v0.1/validate_package.py
```

Validator использует только стандартную библиотеку Python и проверяет синтетические fixtures и SHA-256 inventory.
