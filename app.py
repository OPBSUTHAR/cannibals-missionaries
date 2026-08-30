from collections import deque
import tkinter as tk


def find_solution():
  start = (3, 3, 1)
  goal = (0, 0, 0)
  queue = deque([(start, [start])])
  visited = {start}
  moves = [(1, 0), (2, 0), (0, 1), (0, 2), (1, 1)]

  while queue:
    state, path = queue.popleft()
    m, c, boat = state
    if state == goal:
      return path

    for dm, dc in moves:
      if boat == 1:
        nm, nc, nboat = m - dm, c - dc, 0
      else:
        nm, nc, nboat = m + dm, c + dc, 1

      if 0 <= nm <= 3 and 0 <= nc <= 3:
        left_valid = (nm == 0 or nm >= nc) and (
            (3 - nm) == 0 or (3 - nm) >= (3 - nc)
        )
        if left_valid and (nm, nc, nboat) not in visited:
          visited.add((nm, nc, nboat))
          queue.append(((nm, nc, nboat), path + [(nm, nc, nboat)]))
  return []


class RiverCrossingVisualizer:

  def __init__(self, root, path):
    self.root = root
    self.root.title("Missionaries and Cannibals Visualizer")
    self.path = path
    self.current_step = 0

    self.canvas = tk.Canvas(root, width=700, height=400, bg="lightblue")
    self.canvas.pack(pady=20)

    controls_frame = tk.Frame(root)
    controls_frame.pack()

    self.prev_btn = tk.Button(
        controls_frame,
        text="Previous Step",
        command=self.prev_step,
        state=tk.DISABLED,
    )
    self.prev_btn.pack(side=tk.LEFT, padx=10)

    self.step_label = tk.Label(controls_frame, text="", font=("Arial", 12))
    self.step_label.pack(side=tk.LEFT, padx=10)

    self.next_btn = tk.Button(
        controls_frame, text="Next Step", command=self.next_step
    )
    self.next_btn.pack(side=tk.LEFT, padx=10)

    self.draw_state()

  def draw_state(self):
    self.canvas.delete("all")
    m_left, c_left, boat = self.path[self.current_step]
    m_right, c_right = 3 - m_left, 3 - c_left

    # Draw River
    self.canvas.create_rectangle(
        250, 0, 450, 400, fill="blue", outline="blue"
    )

    # Draw Banks
    self.canvas.create_rectangle(
        0, 0, 250, 400, fill="#2E8B57", outline="#2E8B57"
    )
    self.canvas.create_rectangle(
        450, 0, 700, 400, fill="#2E8B57", outline="#2E8B57"
    )

    # Labels
    self.canvas.create_text(
        125,
        30,
        text=f"Left Bank\nM: {m_left} | C: {c_left}",
        font=("Arial", 14, "bold"),
        fill="white",
    )
    self.canvas.create_text(
        575,
        30,
        text=f"Right Bank\nM: {m_right} | C: {c_right}",
        font=("Arial", 14, "bold"),
        fill="white",
    )

    # Draw Boat position
    boat_x = 300 if boat == 1 else 400
    self.canvas.create_rectangle(
        boat_x, 250, boat_x + 100, 300, fill="saddlebrown"
    )

    # Draw Left Bank Entities
    for i in range(m_left):
      self.canvas.create_oval(
          40 + (i * 30), 100, 65 + (i * 30), 125, fill="orange"
      )
      self.canvas.create_text(
          52 + (i * 30), 112, text="M", font=("Arial", 10, "bold")
      )
    for i in range(c_left):
      self.canvas.create_oval(
          40 + (i * 30), 150, 65 + (i * 30), 175, fill="red"
      )
      self.canvas.create_text(
          52 + (i * 30), 162, text="C", font=("Arial", 10, "bold")
      )

    # Draw Right Bank Entities
    for i in range(m_right):
      self.canvas.create_oval(
          490 + (i * 30), 100, 515 + (i * 30), 125, fill="orange"
      )
      self.canvas.create_text(
          502 + (i * 30), 112, text="M", font=("Arial", 10, "bold")
      )
    for i in range(c_right):
      self.canvas.create_oval(
          490 + (i * 30), 150, 515 + (i * 30), 175, fill="red"
      )
      self.canvas.create_text(
          502 + (i * 30), 162, text="C", font=("Arial", 10, "bold")
      )

    self.step_label.config(
        text=f"Step {self.current_step + 1} of {len(self.path)}"
    )

    if self.current_step == 0:
      self.prev_btn.config(state=tk.DISABLED)
    else:
      self.prev_btn.config(state=tk.NORMAL)

    if self.current_step == len(self.path) - 1:
      self.next_btn.config(state=tk.DISABLED)
    else:
      self.next_btn.config(state=tk.NORMAL)

  def next_step(self):
    if self.current_step < len(self.path) - 1:
      self.current_step += 1
      self.draw_state()

  def prev_step(self):
    if self.current_step > 0:
      self.current_step -= 1
      self.draw_state()


if __name__ == "__main__":
  path = find_solution()
  root = tk.Tk()
  app = RiverCrossingVisualizer(root, path)
  root.mainloop()