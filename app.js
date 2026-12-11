const devices = window.GP08_DEVICES || [];
let selectedTag = "S01";

const $ = (id) => document.getElementById(id);
const signalClass = (signal) => ["DI","DO","AI","AO","HSC"].includes(signal) ? signal : signal;

function iconSvg(type){
  const common = 'fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"';
  const paths = {
    thermometer:`<path ${common} d="M45 25a12 12 0 0 1 24 0v48a24 24 0 1 1-24 0z"/><path ${common} d="M57 40v47"/>`,
    ultrasonic:`<path ${common} d="M35 35h50v28H35z"/><path ${common} d="M60 63v25M45 88h30M25 25q35-25 70 0M17 13q43-36 86 0"/>`,
    flow:`<path ${common} d="M18 48h84M18 68h84M32 35l-14 13 14 13M88 55l14 13-14 13"/><circle ${common} cx="60" cy="58" r="18"/>`,
    float:`<path ${common} d="M60 18v44M60 62l-20 22M60 62l20 22"/><circle ${common} cx="60" cy="91" r="13"/>`,
    heater:`<path ${common} d="M22 60h76M30 40v40M45 40v40M60 40v40M75 40v40M90 40v40"/>`,
    pump:`<circle ${common} cx="60" cy="60" r="35"/><path ${common} d="M60 25v35l25 17M60 60 34 79M60 60l25-17"/>`,
    valve:`<path ${common} d="M20 60h80M35 40l25 20-25 20zM85 40 60 60l25 20zM60 20v20M45 20h30"/>`,
    plc:`<rect ${common} x="22" y="25" width="76" height="70" rx="7"/><path ${common} d="M35 40h50M35 55h12M53 55h12M71 55h12M35 72h50M35 84h50"/>`,
    module:`<rect ${common} x="28" y="20" width="64" height="80" rx="6"/><path ${common} d="M42 35h36M42 50h36M42 65h36M42 80h36"/>`,
    power:`<rect ${common} x="25" y="25" width="70" height="70" rx="7"/><path ${common} d="M60 35v28M47 50h26M42 78h36"/>`,
    interface:`<rect ${common} x="25" y="28" width="70" height="64" rx="6"/><path ${common} d="M40 45h40M40 60h40M40 75h20"/>`,
    drive:`<rect ${common} x="28" y="15" width="64" height="90" rx="7"/><circle ${common} cx="60" cy="43" r="12"/><path ${common} d="M43 72h34M43 84h34"/>`
  };
  return `<svg viewBox="0 0 120 120" aria-hidden="true">${paths[type] || paths.interface}</svg>`;
}

function renderPins(){
  const left = devices.filter(d => ["S01","S02","S03","S04"].includes(d.tag));
  const right = devices.filter(d => ["Y01","Y02","Y03"].includes(d.tag));
  $("leftPins").innerHTML = left.map(pinHtml).join("");
  $("rightPins").innerHTML = right.map(pinHtml).join("");
  document.querySelectorAll(".pin").forEach(el => el.addEventListener("click", () => selectDevice(el.dataset.tag)));
}
function pinHtml(d){
  return `<button class="pin" data-tag="${d.tag}"><span class="pin-code ${d.signal}">${d.tag}</span><span class="pin-name">${d.name}</span></button>`;
}

function renderList(){
  const q = $("search").value.trim().toLowerCase();
  const f = $("filter").value;
  const filtered = devices.filter(d => {
    const matchesText = `${d.tag} ${d.name} ${d.model} ${d.group}`.toLowerCase().includes(q);
    const matchesFilter = f === "ALL" || d.signal === f || (f === "POWER" && d.signal === "POWER") || (f === "CTRL" && d.signal === "CTRL");
    return matchesText && matchesFilter;
  });
  $("resultCount").textContent = `${filtered.length} elementos`;
  $("deviceList").innerHTML = filtered.map(d => `
    <button class="device-item ${d.tag === selectedTag ? "active" : ""}" data-tag="${d.tag}">
      <span class="tag">${d.tag}</span><span class="name">${d.name}</span><span class="signal ${d.signal}">${d.signal}</span>
    </button>`).join("");
  $("emptyState").hidden = filtered.length !== 0;
  document.querySelectorAll(".device-item").forEach(el => el.addEventListener("click", () => selectDevice(el.dataset.tag)));
}
function selectDevice(tag){
  const d = devices.find(x => x.tag === tag);
  if(!d) return;
  selectedTag = tag;
  renderList();
  const imageType = d.image || "interface";
  const source = d.url ? `<a class="source-link" href="${d.url}" target="_blank" rel="noopener">Consultar documentación del fabricante ↗</a>` : "";
  $("detail").innerHTML = `
    <div class="detail-head"><div><span class="section-kicker">FICHA TÉCNICA · ${d.group.toUpperCase()}</span><h2>${d.name}</h2><p>${d.model}</p></div><span class="detail-tag">${d.tag}</span></div>
    <div class="detail-body">
      <div class="device-visual">${iconSvg(imageType)}</div>
      <div class="specs">
        ${spec("Tipo de señal",d.signalText)}
        ${spec("Dirección PLC",d.address)}
        ${spec("Alimentación",d.power)}
        ${spec("Rango / capacidad",d.range)}
        ${spec("Tipo de dato",d.data)}
        ${spec("Módulo / conexión",d.module)}
        ${spec("Dirección IEC",d.iec)}
      </div>
    </div>
    <div class="detail-section"><h3>Principio de funcionamiento</h3><p>${d.principle}</p></div>
    <div class="detail-section"><h3>Función en el proceso</h3><p>${d.function}</p></div>
    <div class="detail-section"><h3>Recomendaciones de conexión</h3><p>${d.connection}</p></div>
    <div class="detail-section"><h3>Precauciones</h3><p>${d.precautions}</p></div>
    <div class="detail-section"><h3>Fuente técnica</h3><p>${d.source}</p>${source}</div>`;
}
function spec(label,value){return `<div class="spec"><small>${label}</small><b>${value || "Por confirmar"}</b></div>`;}

function renderTable(){
  $("ioTable").innerHTML = devices.map(d => `<tr><td><b>${d.tag}</b></td><td>${d.name}</td><td>${d.group}</td><td><span class="signal ${d.signal}">${d.signal}</span> ${d.signalText}</td><td>${d.address}</td></tr>`).join("");
}

function updateSimulation(){
  const temp = Number($("tempSlider").value);
  const level = Number($("levelSlider").value);
  const pressure = Number($("pressureSlider").value);
  const flow = Number($("flowSlider").value);
  $("tempValue").textContent = `${temp.toFixed(1)} °C`;
  $("levelValue").textContent = `${level} %`;
  $("pressureValue").textContent = `${pressure.toFixed(1)} bar`;
  $("flowValue").textContent = `${flow.toFixed(1)} L/min`;
  $("tankWater").style.height = `${level}%`;
  $("tankTempLabel").textContent = `${temp.toFixed(1)} °C`;
  $("statusBar").textContent = `PLC SIMULADO | Temperatura: ${temp.toFixed(1)} °C | Nivel: ${level} %`;

  const auto = $("autoMode").checked;
  let pump = level > 10 && flow > 0;
  let valve = level < 35;
  let heater = level >= 20 && flow > 0 && temp < 68;
  if(temp >= 70 || level < 20 || flow <= 0) heater = false;
  if(!auto){ heater = false; pump = false; valve = false; }
  const states = [
    ["Resistencia eléctrica",heater],
    ["Bomba de circulación",pump],
    ["Electroválvula",valve]
  ];
  $("actuatorStates").innerHTML = states.map(([name,on]) => `
    <div class="actuator-card"><b>${name}</b>
      <span class="state-badge ${on?"on":"off"}">${auto?"AUTOMÁTICA":"MANUAL"}: ${on?"ON":"OFF"}</span>
      <div class="state-text ${on?"on":"off"}">${on?"ENCENDIDA":"APAGADA"}</div>
    </div>`).join("");

  let message = "Simulación educativa: los valores no provienen de sensores físicos.";
  if(level < 20) message = "SEGURIDAD: nivel insuficiente. La resistencia permanece desactivada.";
  else if(flow <= 0) message = "SEGURIDAD: no se detecta circulación. La resistencia permanece desactivada.";
  else if(temp >= 70) message = "Consigna de 70 °C alcanzada: calentamiento desactivado.";
  $("safetyMessage").textContent = message;
}

$("search").addEventListener("input",renderList);
$("filter").addEventListener("change",renderList);
$("clearFilters").addEventListener("click",()=>{$("search").value="";$("filter").value="ALL";renderList();});
["tempSlider","levelSlider","pressureSlider","flowSlider","autoMode"].forEach(id => $(id).addEventListener("input",updateSimulation));

$("deviceTotal").textContent = devices.length;
renderPins();
renderList();
renderTable();
selectDevice("S01");
updateSimulation();
