# Создание объектов и зависимости

- [Ответственность и зависимости](#ответственность-и-зависимости)
- [Интерфейс и реализация](#интерфейс-и-реализация)
- [Фабрика](#фабрика)
- [Передача зависимости через конструктор](#передача-зависимости-через-конструктор)
- [Поэтапное создание объекта](#поэтапное-создание-объекта)
- [Builder и цепочки вызовов](#builder-и-цепочки-вызовов)
- [Проверка данных в build](#проверка-данных-в-build)
- [Совместное использование](#совместное-использование)
- [Рефакторинг и проверка результата](#рефакторинг-и-проверка-результата)
- [Справочные материалы](#справочные-материалы)

## Ответственность и зависимости

Утилита выводит показания датчиков температуры. В режиме `plain` строка выглядит как `cpu=62`, в режиме `label` - как `[cpu] 62`. Пользователь выбирает формат один раз при запуске

```cpp
#include <ostream>
#include <stdexcept>
#include <string>

struct Reading {
  std::string sensor;
  int value;
};

void printReading(std::ostream &out, const Reading &r, const std::string &mode) {
  if (mode == "plain")
    out << r.sensor << "=" << r.value;
  else if (mode == "label")
    out << "[" << r.sensor << "] " << r.value;
  else
    throw std::invalid_argument("Unknown format: " + mode);
}
```

Для каждой строки функция проверяет имя режима, выбирает оформление и пишет результат в поток. Теперь те же строки нужны в окне диагностики. Окно принимает готовый текст. Правила оформления удобно вынести в отдельную операцию, доступную обоим местам вывода

Разделение задачи на части называют декомпозицией (decomposition). Границы частей удобно провести по причинам изменения кода

| Изменение                                      | Где оно должно происходить   |
| ---------------------------------------------- | ---------------------------- |
| В режиме `label` нужны круглые скобки          | В реализации формата `label` |
| Для режима `plain` появилось второе имя `text` | В месте выбора формата       |
| В отчете нужна нумерация строк                 | В коде печати отчета         |

Ответственность (responsibility) определяет, какую задачу решает модуль. Связность внутри модуля (cohesion) показывает, насколько тесно его операции связаны с этой задачей. У класса с высокой связностью методы работают на одну цель

Зависимость (dependency) возникает, когда один компонент использует другой. Например, `printReading` использует `Reading` и `std::ostream`. Зацепление (coupling) характеризует степень зависимости между модулями. При слабом зацеплении модулю достаточно знать открытые операции другого модуля. Его внутреннее устройство может меняться при сохранении поведения этих операций

## Интерфейс и реализация

Для обоих способов вывода достаточно одной операции. Она принимает показание и возвращает строку без перевода строки. Это контракт интерфейса `Formatter`

```cpp
class Formatter {
public:
  virtual ~Formatter() = default;
  virtual std::string format(const Reading &r) const = 0;
};
```

[Абстрактный класс](06-polymorphism.md#абстрактный-класс-и-интерфейс) описывает общую операцию. Каждый производный класс задает свою реализацию

```cpp
class PlainFormatter final : public Formatter {
public:
  std::string format(const Reading &r) const override {
    return r.sensor + "=" + std::to_string(r.value);
  }
};

class LabelFormatter final : public Formatter {
public:
  std::string format(const Reading &r) const override {
    return "[" + r.sensor + "] " + std::to_string(r.value);
  }
};
```

Текст можно получить отдельно от вывода

```cpp
LabelFormatter label;
auto line = label.format({"cpu", 62});
```

В `line` лежит строка `"[cpu] 62"`. Ее можно передать окну, записать в файл или сравнить с ожидаемой строкой в тесте

## Фабрика

Порождающие паттерны (creational patterns) описывают способы создания объектов. Фабрика (Factory) сосредотачивает выбор конкретного типа и вызов его конструктора в одном месте

Здесь имя режима известно во время выполнения. Фабричная функция сопоставляет каждому имени способ создания объекта и возвращает указатель на общий интерфейс

```cpp
#include <memory>

std::unique_ptr<Formatter> makeFormatter(const std::string &mode) {
  if (mode == "plain") return std::make_unique<PlainFormatter>();
  if (mode == "label") return std::make_unique<LabelFormatter>();
  throw std::invalid_argument("Unknown format: " + mode);
}
```

`std::make_unique<LabelFormatter>()` создает объект и возвращает `std::unique_ptr<LabelFormatter>`. При возврате из функции владение переходит к `std::unique_ptr<Formatter>`. [Виртуальный деструктор](05-inheritance-virtual.md#виртуальный-деструктор) обеспечивает вызов деструктора конкретного класса при удалении через базовый указатель

```cpp
auto formatter = makeFormatter("plain");
auto first = formatter->format({"cpu", 62});
auto second = formatter->format({"gpu", 51});
```

Фабрика выбирает тип один раз. Оба вызова `format` используют один объект. Выбор реализации виртуальной функции при вызове через указатель описан в разделе про [динамический полиморфизм](06-polymorphism.md#динамический-полиморфизм)

Такой вариант часто называют простой фабрикой (Simple Factory). В паттерне Factory Method базовый класс объявляет виртуальную операцию создания. Производные классы переопределяют ее. Для выбора по короткому списку имен достаточно свободной функции

### Каталог способов создания

Для большого числа имен пары "имя - функция создания" можно хранить в таблице. Каждая функция возвращает один и тот же тип `std::unique_ptr<Formatter>`

```cpp
#include <map>

using Creator = std::unique_ptr<Formatter> (*)();

const std::map<std::string, Creator> catalog{
  {"plain", []() -> std::unique_ptr<Formatter> {
    return std::make_unique<PlainFormatter>();
  }},
  {"label", []() -> std::unique_ptr<Formatter> {
    return std::make_unique<LabelFormatter>();
  }}
};
```

Лямбда без захвата преобразуется в указатель на функцию подходящего типа. Явный тип результата у обеих лямбд совпадает с типом результата в `Creator`

```cpp
std::unique_ptr<Formatter> fromCatalog(const std::string &mode) {
  auto it = catalog.find(mode);
  if (it == catalog.end())
    throw std::invalid_argument("Unknown format: " + mode);
  return it->second();
}
```

`it->second` дает указатель на функцию. Скобки в `it->second()` вызывают ее. Каждый вызов создает отдельный объект

## Передача зависимости через конструктор

Объект `Printer` получает готовый форматтер через конструктор. Такой способ передачи зависимости называют constructor injection

```cpp
class Printer {
  const Formatter &formatter;

public:
  explicit Printer(const Formatter &formatter) : formatter{formatter} {}

  void print(std::ostream &out, const Reading &r) const {
    out << formatter.format(r);
  }
};
```

`Printer` делегирует подготовку текста объекту `formatter` через вызов `format(r)`. Для печати достаточно знать интерфейс `Formatter`. Список имен режимов и конструкторы конкретных классов остаются в фабрике

```cpp
#include <iostream>

auto formatter = makeFormatter("label");
Printer printer{*formatter};
printer.print(std::cout, {"cpu", 62});
```

Выражение `*formatter` дает ссылку на объект. Владельцем остается [std::unique_ptr](03-lifetime-raii.md#stdunique_ptr). Объект форматтера должен жить дольше всех обращений к нему через `Printer`

При передаче `*makeFormatter("label")` прямо в конструктор временный владелец освободит объект в конце выражения. Внутри `Printer` останется висячая ссылка. Именованная переменная `formatter` в примере сохраняет объект до конца блока

Для проверки подойдет и обычный локальный объект

```cpp
#include <cassert>
#include <sstream>

PlainFormatter plain;
Printer printer{plain};
std::ostringstream out;
printer.print(out, {"cpu", 62});
assert(out.str() == "cpu=62");
```

## Поэтапное создание объекта

Для одиночного показания достаточно `Reading{"cpu", 62}`. У отчета есть заголовок, набор показаний и дополнительная настройка. Одну строку можно отметить звездочкой (highlight) по имени датчика

```cpp
#include <optional>
#include <vector>

struct Report {
  std::string title;
  std::vector<Reading> readings;
  std::optional<std::string> highlight;
};
```

Отчет владеет заголовком и показаниями. Такая связь целого и его частей называется композицией (composition). При копировании `Report` копируются и его данные

Если все данные известны сразу, отчет удобно создать одной инициализацией

```cpp
Report report{"Board", {{"cpu", 62}, {"gpu", 51}}, "gpu"};
```

При чтении настроек имя отмеченного датчика может прийти раньше самих показаний. Существование такого датчика можно проверить после получения всей последовательности

Строитель (Builder) хранит промежуточные данные, принимает их по частям и выдает готовый объект вызовом `build()`

## Builder и цепочки вызовов

```cpp
#include <utility>

class ReportBuilder {
  Report draft;

public:
  ReportBuilder &title(std::string text) {
    draft.title = std::move(text);
    return *this;
  }

  ReportBuilder &add(Reading reading) {
    draft.readings.push_back(std::move(reading));
    return *this;
  }

  ReportBuilder &highlight(std::string sensor) {
    draft.highlight = std::move(sensor);
    return *this;
  }

  Report build() const;
};
```

Каждый метод возвращает `ReportBuilder&`. Выражение `*this` обозначает текущий объект. Следующий вызов в цепочке продолжает менять тот же черновик

```cpp
ReportBuilder builder;
builder.title("Board").highlight("gpu");
builder.add({"cpu", 62}).add({"gpu", 51});
auto report = builder.build();
```

Возврат по значению создал бы отдельный объект для следующего вызова. В такой цепочке `builder` сохранил бы только изменения от первого вызова в каждой строке

## Проверка данных в build

Ограничение на одно значение можно проверить при его получении. Например, в `add` можно сразу проверить имя датчика. Для проверки связей между полями нужен заполненный черновик

```cpp
#include <algorithm>

Report ReportBuilder::build() const {
  if (draft.title.empty()) throw std::invalid_argument("Missing title");
  if (draft.readings.empty()) throw std::invalid_argument("Empty report");

  if (draft.highlight) {
    auto it = std::ranges::find(draft.readings, *draft.highlight, &Reading::sensor);
    if (it == draft.readings.end())
      throw std::invalid_argument("Unknown sensor: " + *draft.highlight);
  }
  return draft;
}
```

Вызов `std::ranges::find` сравнивает выбранное имя с полем `sensor` каждого показания. Указатель `&Reading::sensor` служит проекцией. При пустом `highlight` проверка пропускается

`build() const` возвращает копию черновика. После успешного вызова строитель можно дополнить. Первый отчет сохранит свои данные

```cpp
ReportBuilder builder;
builder.title("Board").add({"cpu", 62});
auto first = builder.build();
builder.add({"gpu", 51});
auto second = builder.build();

assert(first.readings.size() == 1);
assert(second.readings.size() == 2);
```

При ошибке `build()` выбрасывает исключение. Черновик остается доступен для исправления. Для нового независимого отчета удобно создать отдельный `ReportBuilder`

Проверки в этом примере относятся к пути создания через `ReportBuilder`. У `Report` открытые поля, поэтому прямая инициализация позволяет задать произвольные данные. Если ограничения должны выполняться для каждого экземпляра, проверку стоит перенести в конструктор `Report` и закрыть поля от прямой записи

## Совместное использование

При выводе отчета за расположение строк отвечает функция `printReport`. Она отмечает выбранный датчик и поручает печать каждого показания объекту `Printer`

```cpp
void printReport(std::ostream &out, const Report &report, const Printer &printer) {
  out << report.title << "\n";
  for (const auto &r : report.readings) {
    if (report.highlight == r.sensor) out << "* ";
    printer.print(out, r);
    out << "\n";
  }
}
```

В точке запуска программы видны порядок создания объектов и время жизни владельца форматтера

```cpp
int main() {
  auto formatter = makeFormatter("label");
  Printer printer{*formatter};

  auto report = ReportBuilder{}
    .title("Board")
    .highlight("gpu")
    .add({"cpu", 62})
    .add({"gpu", 51})
    .build();

  printReport(std::cout, report, printer);
}
```

```text
Board
[cpu] 62
* [gpu] 51
```

## Рефакторинг и проверка результата

Рефакторинг меняет устройство кода с сохранением наблюдаемого поведения. При переносе выбора формата из `printReading` в фабрику можно сравнить результаты обеих версий для одних и тех же входных данных

```cpp
void checkFormat(const std::string &mode, const Reading &r) {
  std::ostringstream before, after;
  printReading(before, r, mode);

  auto formatter = makeFormatter(mode);
  Printer printer{*formatter};
  printer.print(after, r);

  assert(before.str() == after.str());
}
```

```cpp
checkFormat("plain", {"cpu", 62});
checkFormat("label", {"gpu", 51});
```

Для неизвестного имени обе версии выбрасывают `std::invalid_argument`. В исходном варианте ошибка возникала при печати первой строки. Теперь она возникает при выборе формата, еще до получения показаний. Для пустого набора данных это отдельное изменение поведения, которое стоит проверить явно

## Справочные материалы

- [Абстрактные классы](https://eel.is/c++draft/class.abstract) и [виртуальные функции](https://eel.is/c++draft/class.virtual)
- [Конструкторы std::unique_ptr](https://eel.is/c++draft/unique.ptr.single.ctor) и [std::make_unique](https://eel.is/c++draft/unique.ptr.create)
- [Время жизни временных объектов](https://eel.is/c++draft/class.temporary)
- [Разновидности фабрик](https://refactoring.guru/design-patterns/factory-comparison)
- [Builder](https://refactoring.guru/design-patterns/builder)
