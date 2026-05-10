# ⚡ Advanced Waybar Configuration

Uma configuração personalizada da entity["software","Waybar","Wayland status bar"] para entity["software","Hyprland","Wayland compositor"] focada em:

* Minimalismo
* Performance
* Visual Cyberpunk/Kali
* Integração com Hyprland
* Controle multimídia
* Widgets personalizados
* Drawer de energia estilo moderno

---

# 🖼️ Features

✔ Workspaces dinâmicos

✔ Controle de mídia (MPRIS)

✔ Monitoramento de CPU e RAM

✔ Controle de volume integrado

✔ Central de notificações (SwayNC)

✔ Relógio customizado em Python

✔ Drawer animado de energia

✔ Atualização automática de wallpaper

✔ Integração total com Hyprland

---

# 📦 Dependências

## Core

```bash
sudo pacman -S waybar
```

## Controle de volume

```bash
sudo pacman -S pavucontrol
```

## Notificações

```bash
sudo pacman -S swaync
```

## Tela de bloqueio

```bash
sudo pacman -S swaylock
```

## Menu de logout

```bash
yay -S wlogout
```

## Python

```bash
sudo pacman -S python
```

---

# 🧠 Estrutura da Barra

```txt
┌────────────────────────────────────────────────────┐
│ Workspaces | Wallpaper | Window | MPRIS | System │
└────────────────────────────────────────────────────┘
```

---

# ⚙️ Configuração Base

```json
{
  "layer": "bottom",
  "position": "top",
  "height": 2,
  "spacing": 2,
  "exclusive": true,
  "gtk-layer-shell": true,
  "passthrough": false,
  "fixed-center": true
}
```

## Explicação

| Opção          | Função                     |
| -------------- | -------------------------- |
| `layer`        | Camada da barra            |
| `position`     | Posição na tela            |
| `height`       | Altura da barra            |
| `exclusive`    | Reserva espaço da tela     |
| `fixed-center` | Mantém alinhamento central |

---

# 🖥️ Workspaces

```json
"hyprland/workspaces": {
  "format": "{id}",
  "on-scroll-up": "hyprctl dispatch workspace e+1",
  "on-scroll-down": "hyprctl dispatch workspace e-1",
  "active-only": false,
  "all-outputs": true
}
```

## Recursos

✔ Scroll troca workspaces

✔ Multi-monitor

✔ Integração direta com Hyprland

---

# 🪟 Window Title

```json
"hyprland/window": {
  "format": "󰣇  {title}",
  "max-length": 40,
  "separate-outputs": true
}
```

Mostra:

* Nome da janela ativa
* Ícone personalizado
* Limite de caracteres

---

# 🎵 MPRIS

```json
"mpris": {
  "dynamic-order":["artist", "title"],
  "format":"{player_icon} {dynamic}",
  "format-paused":"{status_icon} <i>{dynamic}</i>",
  "status-icons": {
    "paused": ""
  },
  "player-icons": {
    "default": ""
  }
}
```

Compatível com:

* Spotify
* Firefox
* Chromium
* VLC
* MPV

---

# 📊 System Monitor

## CPU

```json
"cpu": {
  "format": " {usage}%",
  "interval": 1,
  "tooltip": true
}
```

## RAM

```json
"memory": {
  "format": " {used:0.1f}Gi"
}
```

---

# 🔊 Audio

```json
"pulseaudio": {
  "format": "{icon} {volume}%",
  "format-muted": " muted",
  "format-icons": {
    "headphone": "",
    "default": [" ", " ", " "]
  },
  "on-click": "pavucontrol"
}
```

## Recursos

✔ Clique abre mixer

✔ Ícones dinâmicos

✔ Detecção de headphone

---

# 🔔 Notifications

```json
"custom/notification": {
  "escape": true,
  "exec": "swaync-client -swb",
  "exec-if": "which swaync-client",
  "format": "{icon}",
  "format-icons": {
    "none": "󰅺",
    "notification": "󰡟"
  },
  "on-click": "sleep 0.1 && swaync-client -t -sw",
  "return-type": "json",
  "tooltip": false
}
```

Integração completa com:

* SwayNC
* notificações do sistema
* modo silencioso

---

# 🕒 Relógio Python

```json
"custom/clock": {
  "exec": "python3 /home/dias/.config/waybar/relogio.py",
  "format": "󱑂  {}",
  "interval": 1,
  "return-type": "json"
}
```

## Recursos

✔ Relógio customizado

✔ Atualização em tempo real

✔ Script externo em Python

---

# ⚡ Power Drawer

```json
"group/power": {
  "orientation": "inherit",
  "drawer": {
    "transition-duration": 500,
    "children-class": "not-power",
    "transition-left-to-right": false
  },
  "modules": [
    "custom/power",
    "custom/quit",
    "custom/lock",
    "custom/reboot"
  ]
}
```

## Recursos

✔ Drawer animado

✔ Menu compacto

✔ Power menu moderno

✔ Integração com Wlogout

---

# 🔌 Power Modules

## Shutdown

```json
"custom/power": {
  "format": "⏻",
  "tooltip": false,
  "on-click": "wlogout -p layer-shell &"
}
```

## Exit Hyprland

```json
"custom/quit": {
  "format": "󰈆",
  "tooltip": false,
  "on-click": "hyprctl dispatch exit"
}
```

## Lock

```json
"custom/lock": {
  "format": "󰌾",
  "tooltip": false,
  "on-click": "swaylock"
}
```

## Reboot

```json
"custom/reboot": {
  "format": "󰜉",
  "tooltip": false,
  "on-click": "systemctl reboot"
}
```

---

# 🖼️ Wallpaper Automation

```json
"custom/wallpaper_updater": {
  "exec": "python3 ~/.config/hypr/scripts/wallpaper.py",
  "interval": 1800,
  "format": ""
}
```

## Recursos

✔ Wallpaper automático

✔ Atualização a cada 30 minutos

✔ Script externo em Python

---

# 🚀 Inicialização no Hyprland

No `hyprland.conf`:

```ini
exec-once = waybar
```

---

# 🔄 Reiniciar Waybar

```bash
pkill waybar && waybar
```

---

# 🎨 Estilo

Tema inspirado em:

* Kali Linux
* Cyberpunk
* Minimalismo moderno
* HUD futurista
* Wayland setups modernos

---

# 🧩 Melhorias Futuras

* GPU Monitor
* Weather Widget
* Cava Audio Visualizer
* Integração Spotify avançada
* Dashboard lateral
* Blur avançado
* Widgets animados

---

# 🐧 Sistema

* Arch Linux
* Hyprland
* Wayland
* PipeWire
* Python
* AMD Ryzen 7 1700

---

# 💀 Final

```txt
> Minimal. Fast. Clean.
```
