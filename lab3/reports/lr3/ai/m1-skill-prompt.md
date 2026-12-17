Застосуй tracker-slice v1 до зрізу B. Тест test_status_forbidden[RESOLVED-NEW] (T10) очікує 409 і статус RESOLVED після повторного GET. Нижче фактичний результат і моя гіпотеза. Зістав причину з контрактом і внеси мінімальну зміну в реалізації. Змінювати можна лише файли app/ цього зрізу; тести й документи не чіпай. План підтверджую наперед.

Гіпотеза: таблиця переходів дозволяє вихід із RESOLVED; алгоритм перевірки справний, бо інші заборони діють.

```
=================================== FAILURES ===================================
_____________________ test_status_forbidden[RESOLVED-NEW] ______________________
tests/test_changes.py:140: in test_status_forbidden
    assert response.status_code == 409
E   assert 200 == 409
E    +  where 200 = <Response [200 OK]>.status_code
=========================== short test summary info ============================
FAILED tests/test_changes.py::test_status_forbidden[RESOLVED-NEW] - assert 20...
1 failed, 128 passed in 3.11s
```
