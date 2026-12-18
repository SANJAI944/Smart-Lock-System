# Smart Lock System

[**Open live demo**](https://sanjai944.github.io/demos/lock/)

Try the browser simulation with a temporary passphrase. It resets when you reload.

[Open in Google Colab](https://colab.research.google.com/github/SANJAI944/Smart-Lock-System/blob/main/Smart_Lock_System.ipynb) · [View the notebook](Smart_Lock_System.ipynb)

A Python chatbot by [Sanjai T.](https://sanjai944.github.io/) that simulates a door lock. Each session starts locked. You choose a temporary password and use text commands to check or change the door state.

## Try it

Open the Colab link and run the code cell, or download the repository and run the following command with Python 3 in a terminal.

```sh
python smart_lock.py
```

Only the Python standard library is required. Choose a throwaway password for the simulation. Enter it only at the separate password prompt.

| Command | Response |
| --- | --- |
| `status` or `Is my door locked?` | Reports the current state |
| `unlock` | Prompts for the password. A wrong attempt leaves the state unchanged. |
| `lock` | Locks the simulated door |
| `exit` | Ends the session |

## How it works

The `SmartLock` class stores the current state in memory. The chatbot uses `getpass` for password entry and checks the supplied value before unlocking. Restarting the program resets the simulation. No password file or hardware connection is required.

This is a classroom demonstration. It has no physical actuator, persistent access control or attempt limits. Do not use it to secure a real door.

## Tests

Run `python -m unittest -v` to check initial state, blank and incorrect passwords, unlocking, relocking and a simulated conversation.
