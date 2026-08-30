import tkinter as tk


def solve():
    initial = (3, 3, 1)
    goal = (0, 0, 0)
    queue = [[initial]]
    visited = {initial}

    moves = [(1, 0), (2, 0), (0, 1), (0, 2), (1, 1)]

    while queue:
        path = queue.pop(0)
        m, c, boat = path[-1]
        if (m, c, boat) == goal:
            return path

        for dm, dc in moves:
            if boat == 1:  # Moving from Left to Right
                nm, nc, nboat = m - dm, c - dc, 0
            else:  # Moving from Right to Left
                nm, nc, nboat = m + dm, c + dc, 1

            if 0 <= nm <= 3 and 0 <= nc <= 3:
                left_m, left_c = nm, nc
                right_m, right_c = 3 - nm, 3 - nc

                safe_left = (left_m == 0 or left_m >= left_c)
                safe_right = (right_m == 0 or right_m >= right_c)

                if safe_left and safe_right and (nm, nc, nboat) not in visited:
                    visited.add((nm, nc, nboat))
                    queue.append(path + [(nm, nc, nboat)])
    return []


class RiverCrossingApp:
    def __init__(self, root):
        self.root = root
        self.path = solve()
        self.total_moves = len(self.path) - 1
        self.root.title(f"Missionaries and Cannibals Visualizer (Total Crossings: {self.total_moves})")
        self.current_step = 0

        self.canvas = tk.Canvas(root, width=800, height=400, bg="lightblue")
        self.canvas.pack(pady=20)

        btn_frame = tk.Frame(root)
        btn_frame.pack()

        self.prev_btn = tk.Button(btn_frame, text="Previous Step", command=self.prev_step, state=tk.DISABLED)
        self.prev_btn.pack(side=tk.LEFT, padx=10)

        self.next_btn = tk.Button(btn_frame, text="Next Step", command=self.next_step)
        self.next_btn.pack(side=tk.LEFT, padx=10)

        self.label = tk.Label(root, text="", font=("Arial", 14))
        self.label.pack(pady=10)

        self.draw()

    def draw(self):
        self.canvas.delete("all")
        self.canvas.create_rectangle(0, 0, 250, 400, fill="#228B22")
        self.canvas.create_rectangle(550, 0, 800, 400, fill="#228B22")
        self.canvas.create_rectangle(250, 0, 550, 400, fill="#4682B4")

        m_left, c_left, boat = self.path[self.current_step]

        self.draw_people(30, 80, m_left, c_left)
        self.draw_people(580, 80, 3 - m_left, 3 - c_left)

        boat_x = 290 if boat == 1 else 450
        self.canvas.create_rectangle(boat_x, 280, boat_x + 60, 330, fill="#8B4513")

        if self.current_step == 0:
            step_text = f"Initial State: All on Left Bank. Optimal Solution requires {self.total_moves} crossings."
        else:
            prev_m, prev_c, prev_boat = self.path[self.current_step - 1]
            dm = abs(m_left - prev_m)
            dc = abs(c_left - prev_c)
            direction = "Left ➔ Right" if prev_boat == 1 else "Left ⬅ Right"
            step_text = f"Step {self.current_step} of {self.total_moves} ({direction}): Moved {dm} M and {dc} C."

        self.label.config(text=step_text)
        self.prev_btn.config(state=tk.NORMAL if self.current_step > 0 else tk.DISABLED)
        self.next_btn.config(state=tk.NORMAL if self.current_step < len(self.path) - 1 else tk.DISABLED)

    def draw_people(self, start_x, start_y, m, c):
        for i in range(m):
            x = start_x + (i % 2) * 45
            y = start_y + (i // 2) * 50
            self.canvas.create_oval(x, y, x + 35, y + 35, fill="#FF6347")
            self.canvas.create_text(x + 17, y + 17, text="M", fill="white", font=("Arial", 12, "bold"))

        for i in range(c):
            x = start_x + 100 + (i % 2) * 45
            y = start_y + (i // 2) * 50
            self.canvas.create_oval(x, y, x + 35, y + 35, fill="#FF8C00")
            self.canvas.create_text(x + 17, y + 17, text="C", fill="white", font=("Arial", 12, "bold"))

    def next_step(self):
        if self.current_step < len(self.path) - 1:
            self.current_step += 1
            self.draw()

    def prev_step(self):
        if self.current_step > 0:
            self.current_step -= 1
            self.draw()


if __name__ == "__main__":
    root = tk.Tk()
    app = RiverCrossingApp(root)
    root.mainloop()