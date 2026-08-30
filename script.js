const moves = [[1, 0], [2, 0], [0, 1], [0, 2], [1, 1]];

function isValidBank(m, c) {
  return (m === 0 || m >= c) && ((3 - m) === 0 || (3 - m) >= (3 - c));
}

function serializeState(state) {
  return state.join(',');
}

function findSolution() {
  const start = [3, 3, 1];
  const goal = [0, 0, 0];
  const queue = [[start]];
  const visited = new Set([serializeState(start)]);

  while (queue.length > 0) {
    const path = queue.shift();
    const state = path[path.length - 1];
    const [m, c, boat] = state;

    if (m === goal[0] && c === goal[1] && boat === goal[2]) {
      return path;
    }

    for (const [dm, dc] of moves) {
      let nm;
      let nc;
      let nboat;

      if (boat === 1) {
        nm = m - dm;
        nc = c - dc;
        nboat = 0;
      } else {
        nm = m + dm;
        nc = c + dc;
        nboat = 1;
      }

      if (nm < 0 || nc < 0 || nm > 3 || nc > 3) {
        continue;
      }

      const leftM = nm;
      const leftC = nc;
      const rightM = 3 - nm;
      const rightC = 3 - nc;

      const safeLeft = leftM === 0 || leftM >= leftC;
      const safeRight = rightM === 0 || rightM >= rightC;

      if (safeLeft && safeRight) {
        const nextState = [nm, nc, nboat];
        const key = serializeState(nextState);

        if (!visited.has(key)) {
          visited.add(key);
          queue.push([...path, nextState]);
        }
      }
    }
  }

  return [];
}

function renderPeople(containerId, missionaryCount, cannibalCount) {
  const container = document.getElementById(containerId);
  container.innerHTML = '';

  for (let i = 0; i < missionaryCount; i += 1) {
    const person = document.createElement('div');
    person.className = 'person missionary';
    person.textContent = 'M';
    container.appendChild(person);
  }

  for (let i = 0; i < cannibalCount; i += 1) {
    const person = document.createElement('div');
    person.className = 'person cannibal';
    person.textContent = 'C';
    container.appendChild(person);
  }
}

function renderStep(stepIndex) {
  const path = solutionPath;
  if (!path || path.length === 0) {
    return;
  }

  const totalMoves = path.length - 1;
  const state = path[stepIndex];
  const [mLeft, cLeft, boat] = state;
  const mRight = 3 - mLeft;
  const cRight = 3 - cLeft;

  document.getElementById('move-summary').textContent = `Total Crossings: ${totalMoves}`;
  document.getElementById('left-stats').textContent = `M: ${mLeft} | C: ${cLeft}`;
  document.getElementById('right-stats').textContent = `M: ${mRight} | C: ${cRight}`;
  renderPeople('left-people', mLeft, cLeft);
  renderPeople('right-people', mRight, cRight);

  const boatElement = document.getElementById('boat');
  const leftPosition = 14;
  const rightPosition = 74;
  boatElement.style.left = `${boat === 1 ? leftPosition : rightPosition}%`;

  const stepLabel = document.getElementById('step-label');
  stepLabel.textContent = `Step ${stepIndex + 1} of ${path.length}`;

  if (stepIndex === 0) {
    document.getElementById('move-detail').textContent = `Initial State: All on Left Bank. Optimal Solution requires ${totalMoves} crossings.`;
  } else {
    const prevState = path[stepIndex - 1];
    const prevM = prevState[0];
    const prevC = prevState[1];
    const prevBoat = prevState[2];
    const dm = Math.abs(mLeft - prevM);
    const dc = Math.abs(cLeft - prevC);
    const direction = prevBoat === 1 ? 'Left ➔ Right' : 'Left ⬅ Right';
    document.getElementById('move-detail').textContent = `Step ${stepIndex} of ${totalMoves} (${direction}): Moved ${dm} M and ${dc} C.`;
  }

  const prevBtn = document.getElementById('prev-btn');
  const nextBtn = document.getElementById('next-btn');
  prevBtn.disabled = stepIndex === 0;
  nextBtn.disabled = stepIndex === path.length - 1;
}

function prevStep() {
  if (currentStep > 0) {
    currentStep -= 1;
    renderStep(currentStep);
  }
}

function nextStep() {
  if (currentStep < solutionPath.length - 1) {
    currentStep += 1;
    renderStep(currentStep);
  }
}

const solutionPath = findSolution();
let currentStep = 0;

if (solutionPath.length === 0) {
  document.getElementById('step-label').textContent = 'No valid solution found';
  document.getElementById('move-summary').textContent = 'Total Crossings: 0';
  document.getElementById('move-detail').textContent = 'No valid solution found.';
} else {
  document.getElementById('prev-btn').addEventListener('click', prevStep);
  document.getElementById('next-btn').addEventListener('click', nextStep);
  renderStep(currentStep);
}
