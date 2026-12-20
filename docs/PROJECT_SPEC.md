LifePilot – dokumentacja projektowa

Wersja: 1.0
Status: Planowanie / rozpoczęcie implementacji
Typ projektu: Aplikacja webowa wykorzystująca Generative AI
Język: Python
Model pracy: Projekt jednoosobowy
Termin prezentacji: 23.01.2027

1. Opis projektu
1.1. Nazwa

LifePilot – AI-powered Personal Life Assistant

1.2. Cel projektu

Celem LifePilot jest stworzenie inteligentnego asystenta pomagającego użytkownikom organizować codzienne obowiązki, zarządzać zadaniami i planować czas.

Aplikacja wykorzystuje modele językowe (LLM), aby przekształcać informacje przekazywane przez użytkownika w uporządkowane zadania, analizować ich priorytety oraz proponować realistyczne harmonogramy.

System nie ogranicza się do generowania odpowiedzi tekstowych. Może również wykonywać konkretne operacje na danych użytkownika poprzez kontrolowane narzędzia.

1.3. Problem biznesowy

Współczesny użytkownik musi zarządzać wieloma obowiązkami jednocześnie:

pracą i nauką,
zakupami,
obowiązkami domowymi,
spotkaniami,
terminami i płatnościami,
aktywnością fizyczną,
sprawami osobistymi.

Informacje są często rozproszone pomiędzy różnymi aplikacjami, notatkami i kalendarzami.

LifePilot ma ograniczyć problem organizacyjnego chaosu poprzez zapewnienie jednego miejsca, w którym użytkownik może opisać swoje obowiązki naturalnym językiem.

1.4. Grupa docelowa
osoby pracujące,
studenci,
osoby prowadzące intensywny tryb życia,
osoby mające trudności z organizacją czasu,
osoby korzystające z wielu narzędzi do zarządzania zadaniami.
1.5. Główna propozycja wartości

Zamiast samodzielnie organizować swoje obowiązki, użytkownik opisuje je LifePilot, a aplikacja pomaga przekształcić je w uporządkowany i wykonalny plan.

2. Zakres funkcjonalny
2.1. MVP – podstawowe funkcjonalności

Pierwsza wersja aplikacji będzie zawierała:

Dodawanie zadań za pomocą naturalnego języka.
Automatyczną ekstrakcję zadań przez LLM.
Rozpoznawanie terminów, kategorii i priorytetów.
Zapisywanie zadań w bazie danych.
Wyświetlanie listy zadań.
Oznaczanie zadań jako wykonane.
Generowanie dziennego harmonogramu.
Chat z asystentem posiadającym dostęp do danych użytkownika.
Możliwość modyfikowania harmonogramu po zaakceptowaniu zmian.
2.2. Rozszerzenia AI

Po ukończeniu MVP zostaną dodane:

RAG – wyszukiwanie informacji w historii i notatkach użytkownika.
Tool calling – wykonywanie operacji na zadaniach.
Planning Agent – planowanie dnia.
Critic Agent – kontrola poprawności harmonogramu.
LangGraph – orkiestracja przepływu agentów.
Langfuse – monitorowanie i ewaluacja działania AI.
2.3. Funkcjonalności poza zakresem MVP

Na początku nie implementujemy:

integracji z Google Calendar,
aplikacji mobilnej,
płatności i subskrypcji,
powiadomień push,
zaawansowanego systemu rekomendacji,
integracji z wieloma zewnętrznymi usługami.
3. Architektura systemu
3.1. Architektura wysokiego poziomu

System będzie składał się z następujących komponentów:

Frontend – Streamlit

Odpowiada za:

interfejs użytkownika,
dashboard,
listę zadań,
prezentację harmonogramu,
komunikację z asystentem.

Backend – FastAPI

Odpowiada za:

REST API,
obsługę żądań,
walidację danych,
logikę biznesową,
komunikację z bazą danych,
kontrolowanie dostępu do funkcji AI.

AI Layer

Odpowiada za:

komunikację z LLM,
ekstrakcję zadań,
generowanie harmonogramów,
RAG,
agentów,
tool calling.

Database Layer

Odpowiada za:

przechowywanie użytkowników,
zadań,
preferencji,
harmonogramów,
historii rozmów.
3.2. Schemat architektury
mermaid
flowchart TD
    U[User] <--> F[Streamlit Frontend]
    F <--> API[FastAPI Backend]

    API --> S[Business Services]
    S --> DB[(PostgreSQL)]
    S --> AI[AI Layer]

    AI --> LLM[LLM API]
    AI --> RAG[RAG / ChromaDB]
    AI --> AG[LangGraph]

    AG --> EX[Task Extraction]
    AG --> PL[Planning Agent]
    AG --> CR[Critic Agent]

    PL --> TOOLS[Controlled Tools]
    TOOLS --> S

    AI --> LF[Langfuse]

3.3. Przepływ danych

Przykładowa interakcja:

Użytkownik wpisuje: „Jutro muszę zrobić zakupy, zapłacić rachunek i znaleźć godzinę na trening”.
Streamlit przesyła tekst do backendu.
FastAPI przekazuje tekst do modułu AI.
LLM analizuje treść i zwraca ustrukturyzowane zadania.
Pydantic waliduje otrzymane dane.
Backend zapisuje zadania w PostgreSQL.
Planning Agent pobiera zadania i preferencje.
Algorytm harmonogramowania proponuje plan.
Critic sprawdza poprawność planu.
Użytkownik otrzymuje propozycję do zaakceptowania.

Ważne: model językowy nie powinien samodzielnie decydować o zapisaniu lub usunięciu danych. Operacje wykonuje backend po walidacji i, w przypadku zmian harmonogramu, akceptacji użytkownika.

4. Technologie
Obszar	Technologia	Zastosowanie
Język	Python 3.12+	Główna logika
Frontend	Streamlit	Interfejs
Backend	FastAPI	REST API
Walidacja	Pydantic	Structured output
ORM	SQLAlchemy	Komunikacja z bazą
Baza danych	PostgreSQL	Dane użytkowników
Baza wektorowa	ChromaDB	RAG
LLM	OpenAI API	Generowanie i analiza
Orkiestracja	LangGraph	Agenci
Monitoring AI	Langfuse	Tracing i ewaluacja
Testy	Pytest	Testy automatyczne
E2E	Playwright	Testy interfejsu
CI/CD	GitHub Actions	Automatyzacja
Formatowanie	Ruff	Jakość kodu
Kontrola wersji	Git + GitHub	Zarządzanie kodem

Na początku można korzystać z SQLite, żeby uprościć lokalne uruchamianie. Po ustabilizowaniu modeli danych przechodzimy na PostgreSQL.

Nie należy integrować wszystkich technologii od pierwszego dnia. Każda powinna zostać dodana wtedy, kiedy pojawi się rzeczywista potrzeba.

5. Projekt bazy danych
5.1. Główne encje

System będzie wykorzystywał następujące tabele:

users
tasks
user_preferences
schedules
schedule_items
conversations
messages
memory_documents
5.2. Schemat relacyjny
mermaid
erDiagram
    USERS ||--o{ TASKS : owns
    USERS ||--o{ USER_PREFERENCES : has
    USERS ||--o{ SCHEDULES : owns
    SCHEDULES ||--o{ SCHEDULE_ITEMS : contains
    TASKS ||--o{ SCHEDULE_ITEMS : scheduled_in
    USERS ||--o{ CONVERSATIONS : has
    CONVERSATIONS ||--o{ MESSAGES : contains
    USERS ||--o{ MEMORY_DOCUMENTS : owns

    USERS {
        int id PK
        string email
        string password_hash
        datetime created_at
    }

    TASKS {
        int id PK
        int user_id FK
        string title
        text description
        string category
        string priority
        string status
        datetime due_date
        int estimated_minutes
        datetime created_at
    }

    USER_PREFERENCES {
        int id PK
        int user_id FK
        string preference_key
        text preference_value
    }

    SCHEDULES {
        int id PK
        int user_id FK
        date schedule_date
        string status
        datetime created_at
    }

    SCHEDULE_ITEMS {
        int id PK
        int schedule_id FK
        int task_id FK
        datetime start_time
        datetime end_time
    }

    CONVERSATIONS {
        int id PK
        int user_id FK
        datetime created_at
    }

    MESSAGES {
        int id PK
        int conversation_id FK
        string role
        text content
        datetime created_at
    }

    MEMORY_DOCUMENTS {
        int id PK
        int user_id FK
        text content
        string source
        datetime created_at
    }

5.3. Szczegóły encji
users

Przechowuje informacje o użytkownikach.

id – identyfikator.
email – adres e-mail.
password_hash – hash hasła, nigdy hasło w postaci jawnej.
created_at – data utworzenia konta.

Na potrzeby pierwszego demo można użyć jednego użytkownika demonstracyjnego i pominąć rejestrację. Autentykację dodamy po uruchomieniu podstawowej aplikacji.

tasks

Najważniejsza tabela aplikacji.

title – nazwa zadania.
description – dodatkowy opis.
category – np. work, personal, shopping, health.
priority – low, medium, high.
status – pending, in_progress, completed, cancelled.
due_date – termin wykonania.
estimated_minutes – szacowany czas.
user_preferences

Przechowuje preferencje użytkownika, np.:

preferowane godziny treningu,
godziny pracy,
preferowany czas rozpoczęcia dnia,
czas przeznaczany na przerwy.
schedules

Reprezentuje plan na konkretny dzień.

schedule_items

Przypisuje zadania do konkretnych przedziałów czasowych.

conversations i messages

Przechowują historię rozmów z asystentem.

memory_documents

Przechowuje tekstowe notatki i informacje wykorzystywane przez moduł RAG. Embeddingi będą przechowywane w ChromaDB, z powiązaniem do identyfikatora dokumentu i użytkownika.

5.4. Ważne reguły biznesowe
Zadanie musi należeć do konkretnego użytkownika.
Zadanie może nie mieć terminu.
Czas wykonania musi być większy od zera.
Zadania wykonane nie powinny automatycznie trafiać do nowego harmonogramu.
Jeden harmonogram nie może zawierać nakładających się przedziałów czasowych.
AI nie może zmieniać danych bez przejścia przez backend.
Dane jednego użytkownika nie mogą być dostępne dla innego użytkownika.
Daty przechowujemy z uwzględnieniem strefy czasowej.
6. Projekt REST API

API będzie komunikować frontend z backendem.

Prefiks wszystkich endpointów: /api/v1

6.1. Health
Metoda	Endpoint	Opis
GET	/health	Sprawdzenie działania backendu
6.2. Tasks
Metoda	Endpoint	Opis
GET	/tasks	Pobranie listy zadań
GET	/tasks/{id}	Pobranie jednego zadania
POST	/tasks	Utworzenie zadania
POST	/tasks/extract	Ekstrakcja zadań przez AI
PATCH	/tasks/{id}	Aktualizacja zadania
DELETE	/tasks/{id}	Usunięcie zadania

Przykładowe żądanie:

json
{
  "title": "Zrobić zakupy",
  "description": "Kupić produkty na weekend",
  "category": "shopping",
  "priority": "medium",
  "estimated_minutes": 45,
  "due_date": null
}

6.3. Planner
Metoda	Endpoint	Opis
POST	/planner/generate	Wygenerowanie harmonogramu
GET	/planner/{date}	Pobranie harmonogramu
POST	/planner/{id}/approve	Akceptacja harmonogramu
POST	/planner/{id}/revise	Zmiana harmonogramu

Przykładowe żądanie:

json
{
  "date": "2027-01-15",
  "working_hours": {
    "start": "09:00",
    "end": "17:00"
  }
}

6.4. Assistant
Metoda	Endpoint	Opis
POST	/assistant/chat	Rozmowa z asystentem
GET	/assistant/history	Historia rozmów

Przykładowe żądanie:

json
{
  "message": "Przeorganizuj mój plan na jutro",
  "conversation_id": 1
}

6.5. Preferences
Metoda	Endpoint	Opis
GET	/preferences	Pobranie preferencji
PUT	/preferences	Aktualizacja preferencji
7. Projekt modułów AI
7.1. Task Extraction

Odpowiada za przekształcanie tekstu na zadania.

Przykład:

Wejście:

„Jutro muszę kupić jedzenie, zapłacić rachunek i zadzwonić do lekarza”.

Oczekiwany wynik:

json
{
  "tasks": [
    {
      "title": "Kupić jedzenie",
      "category": "shopping",
      "priority": "medium",
      "estimated_minutes": 45
    },
    {
      "title": "Zapłacić rachunek",
      "category": "personal",
      "priority": "high",
      "estimated_minutes": 10
    },
    {
      "title": "Zadzwonić do lekarza",
      "category": "health",
      "priority": "medium",
      "estimated_minutes": 10
    }
  ]
}


Ważne: model nie może wymyślać terminów ani szczegółów, których użytkownik nie podał. Brakujące informacje powinny mieć wartość null lub zostać oznaczone jako wymagające doprecyzowania.

7.2. Planning Agent

Odpowiada za przygotowanie harmonogramu.

Dostaje:

listę zadań,
terminy,
dostępność użytkownika,
preferencje,
ograniczenia czasowe.

Wykorzystuje narzędzia:

get_pending_tasks()
get_user_preferences()
check_availability()
create_schedule_draft()
7.3. Critic Agent

Odpowiada za kontrolę planu.

Sprawdza:

konflikty czasowe,
przekroczenie dostępnego czasu,
pominięte pilne zadania,
niewykonalne harmonogramy,
zgodność z preferencjami użytkownika.

Nie powinien bezwarunkowo ufać wynikowi Planning Agenta. Kontrola konfliktów czasowych musi być również wykonywana deterministycznie w Pythonie.

7.4. LangGraph

LangGraph będzie zarządzał przepływem:

mermaid
flowchart TD
    A[User Request] --> B[Extract Context]
    B --> C[Retrieve Memory]
    C --> D[Planning Agent]
    D --> E[Deterministic Validation]
    E --> F{Plan Valid?}
    F -->|No| G[Revise Plan]
    G --> E
    F -->|Yes| H[Critic Agent]
    H --> I[Present Draft]
    I --> J{User Approval?}
    J -->|No| K[Modify Draft]
    K --> D
    J -->|Yes| L[Save Schedule]


Przepływ powinien mieć ograniczoną liczbę prób poprawy planu, żeby uniknąć nieskończonych pętli i niekontrolowanego zużycia API.

8. Ewaluacja

Ewaluacja jest integralną częścią projektu.

Przygotowany zostanie zestaw około 50 przypadków testowych obejmujących różne sytuacje życiowe.

Przykładowe scenariusze:

Użytkownik podaje trzy zadania bez konkretnych godzin.
Użytkownik podaje zadania z różnymi terminami.
Użytkownik ma za mało czasu na wszystkie obowiązki.
Dwa zadania mają ten sam przedział czasowy.
Użytkownik zmienia swoje preferencje.
Użytkownik prosi o przesunięcie zadania.
Użytkownik podaje niejednoznaczne polecenie.
Użytkownik próbuje wykonać operację bez wymaganej akceptacji.
Metryki
Metryka	Sposób pomiaru
Extraction Accuracy	Zgodność wyodrębnionych zadań z odpowiedzią referencyjną
Date Accuracy	Poprawność rozpoznawania dat
Schedule Conflict Rate	Odsetek planów zawierających kolizje
Tool Calling Accuracy	Poprawność wyboru narzędzi
Groundedness	Zgodność odpowiedzi z danymi użytkownika
Latency	Czas odpowiedzi
Cost per Request	Koszt pojedynczego żądania AI

Wyniki będą dokumentowane w docs/evaluation.md.

9. Struktura repozytorium
text
lifepilot/
│
├── frontend/
│   ├── app.py
│   ├── api_client.py
│   ├── pages/
│   │   ├── dashboard.py
│   │   ├── tasks.py
│   │   ├── planner.py
│   │   └── assistant.py
│   └── components/
│
├── backend/
│   └── app/
│       ├── main.py
│       ├── core/
│       │   └── config.py
│       ├── api/
│       │   └── routes/
│       ├── database/
│       │   ├── connection.py
│       │   └── models.py
│       ├── schemas/
│       ├── services/
│       └── repositories/
│
├── ai/
│   ├── extraction/
│   ├── agents/
│   ├── tools/
│   ├── rag/
│   ├── prompts/
│   └── graph/
│
├── evaluation/
│   ├── datasets/
│   ├── metrics.py
│   └── evaluate.py
│
├── tests/
│   ├── unit/
│   ├── integration/
│   └── e2e/
│
├── docs/
│   ├── PROJECT_SPEC.md
│   ├── architecture.md
│   └── evaluation.md
│
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── .agents/
│   └── instructions.md
│
├── .env.example
├── .gitignore
├── AGENTS.md
├── AGENTS_REPORT.md
├── pyproject.toml
└── README.md

10. Standardy programistyczne
Każdy moduł powinien odpowiadać za konkretny obszar funkcjonalności.
Nie umieszczamy całej logiki aplikacji w jednym pliku.
Walidujemy dane wejściowe przy użyciu Pydantic.
Logika biznesowa nie powinna znajdować się w endpointach API.
Nie przechowujemy kluczy API w repozytorium.
Wszystkie operacje AI powinny mieć obsługę błędów.
Kod powinien być formatowany przez Ruff.
Funkcje powinny mieć czytelne nazwy i odpowiedzialności.
Najważniejsze elementy aplikacji powinny mieć testy.
Każda większa funkcjonalność powinna trafiać do Git przez osobny commit.
Zasady bezpieczeństwa
Klucze API przechowujemy w .env.
Plik .env znajduje się w .gitignore.
Użytkownik może odczytywać tylko własne dane.
Narzędzia AI mają dostęp wyłącznie do jawnie zdefiniowanych operacji.
Usuwanie i modyfikowanie danych wymaga walidacji.
Nie wykonujemy poleceń wygenerowanych przez LLM jako kodu.
Dane prywatne nie powinny trafiać do logów monitoringu bez uzasadnienia.
11. Wykorzystanie agentów kodujących

Jeżeli w trakcie pracy zostanie wykorzystany Codex, Claude Code lub inny agent kodujący, repozytorium będzie zawierało:

AGENTS.md – opis architektury, konwencji, komend i zasad pracy.
.agents/ – dodatkowe instrukcje dla agentów.
AGENTS_REPORT.md – raport wykorzystania narzędzi, ich konfiguracji, efektów i ręcznych poprawek.

Każdy wygenerowany fragment kodu powinien zostać przeanalizowany, uruchomiony i przetestowany.

Autor projektu odpowiada za całość oddawanego kodu.

12. Plan realizacji
Etap	Zakres	Rezultat
1	Konfiguracja projektu i backend	Działające API
2	Baza danych i CRUD	Zarządzanie zadaniami
3	Integracja LLM	Ekstrakcja zadań
4	RAG	Pamięć użytkownika
5	LangGraph i tool calling	Agent planujący
6	Streamlit	Interfejs użytkownika
7	Ewaluacja i testy	Zweryfikowany system
8	Dokumentacja i prezentacja	Gotowy projekt
13. Definicja ukończenia projektu

Projekt uznajemy za gotowy, jeżeli:

aplikacja uruchamia się zgodnie z README,
użytkownik może dodawać i zarządzać zadaniami,
AI potrafi wyodrębniać zadania z naturalnego języka,
system potrafi tworzyć harmonogram,
agent wykorzystuje narzędzia,
RAG pobiera właściwe informacje,
system wykrywa konflikty czasowe,
użytkownik zatwierdza zmiany,
istnieją testy automatyczne,
przeprowadzono ewaluację,
repozytorium zawiera wymaganą dokumentację,
demo działa na przygotowanych scenariuszach.

Główna zasada projektu: LifePilot ma nie tylko generować tekst, ale rzeczywiście pomagać użytkownikowi podejmować i realizować decyzje dotyczące organizacji codziennego życia.