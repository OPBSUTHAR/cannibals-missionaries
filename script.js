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
  const queue = [{ state: start, path: [start] }];
  const visited = new Set([serializeState(start)]);

  while (queue.length > 0) {
    const { state, path } = queue.shift();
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

      if (!isValidBank(nm, nc)) {
        continue;
      }

      const nextState = [nm, nc, nboat];
      const key = serializeState(nextState);

      if (!visited.has(key)) {
        visited.add(key);
        queue.push({ state: nextState, path: [...path, nextState] });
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

  const state = path[stepIndex];
  const [mLeft, cLeft, boat] = state;
  const mRight = 3 - mLeft;
  const cRight = 3 - cLeft;

  document.getElementById('left-stats').textContent = `M: ${mLeft} | C: ${cLeft}`;
  document.getElementById('right-stats').textContent = `M: ${mRight} | C: ${cRight}`;
  renderPeople('left-people', mLeft, cLeft);
  renderPeople('right-people', mRight, cRight);

  const boatElement = document.getElementById('boat');
  const leftPosition = 14;
  const rightPosition = 74;
  const boatX = boat === 1 ? leftPosition : rightPosition;
  boatElement.style.left = `${boatX}%`;
  boatElement.textContent = 'Boat';

  document.getElementById('step-label').textContent = `Step ${stepIndex + 1} of ${path.length}`;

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
} else {
  document.getElementById('prev-btn').addEventListener('click', prevStep);
  document.getElementById('next-btn').addEventListener('click', nextStep);
  renderStep(currentStep);
}
