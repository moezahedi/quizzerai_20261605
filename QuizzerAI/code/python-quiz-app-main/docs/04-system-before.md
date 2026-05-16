# System Before Migration (Tkinter)

## Architecture

- **`MainApplication`** (`tk.Tk`): root window, fixed size **960×540**, not resizable
- **Four stacked `tk.Frame` pages** in a dict; `show_frame()` used `tkraise()` to switch views
- **Shared `Score`** instance on the controller
- **`selected_topic`** stored on the main app

## User flow

1. **StartPage** — topic buttons; resets score
2. **LearningMaterialPage** — read-only `tk.Text`; “Next” loads quiz for current material block
3. **QuizPage** — question label + dynamic answer buttons; **`tk.Toplevel`** for correct/incorrect + explanation
4. **ResultPage** — final score; restart returns to start

Learning and quiz **alternated** per material segment (`question_ids` per learning block).

## Tech stack

| Component | Technology |
|-----------|------------|
| UI | Tkinter + ttk |
| Images | Pillow → `ImageTk`, `Canvas` backgrounds |
| Packaging | PyInstaller (`--onefile`) |
| CI | Linux binary build; Windows runner unavailable |

## Known issues and limitations

| Issue | Impact |
|-------|--------|
| **Desktop-only** | No browser access; harder to deploy in schools without installing executables |
| **Fixed window size** | Poor experience on different screens; not responsive |
| **UI/logic coupling** | Navigation and widget code mixed inside page classes |
| **Duplicated background code** | Same Pillow/Canvas setup on every page |
| **`os.getcwd()` for assets** | Fragile paths when run from another directory or CI |
| **Score labels recreated** | `place()` on each refresh without cleanup (widget leak risk) |
| **PyInstaller / xvfb CI** | Heavy pipeline; no simple HTTP health check |
| **Embedding** | Not designed to integrate into a larger website |
| **Accidental dependency** | `quiz_page.py` imported unused `idlelib` code |

## What worked well (carried forward)

- Clear page flow and static Python data models
- Immediate feedback after each answer
- Simple `Score` class and structured question/option/explanation data
