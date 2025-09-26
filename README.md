# PgZero Top-Down Game — Teste Prático (Python)

Este é o meu jogo simples em **PgZero**, desenvolvido para atender aos requisitos do **Teste para Tutores (Python)**: menu clicável, música/sons, múltiplos inimigos com patrulha em áreas, classes próprias e animação de sprites para herói e inimigos.

**Tecnologias/limites exigidos:** `pgzero`, `random` e `Rect` (da `pygame`) — apenas o que o edital permite.

---

## Visão geral

- **Gênero:** aventura top-down (roguelike-lite)  
- **Estados:** Menu → Jogo → Game Over  
- **Menu:** Start / Music ON-OFF / Exit  
- **Herói:** movimento com setas, animação `idle`/`walk`  
- **Inimigos:** 3 inimigos patrulhando toda a área; “perseguem” levemente ao se aproximar  
- **Áudio:** música de fundo (loop) + efeitos de moeda (start) e dano (colisão)  
- **Código limpo:** nomes em inglês, estrutura simples (~200 linhas úteis)

---

## Requisitos do ambiente

- Python 3.10+ (utilizei 3.13 no desenvolvimento)  
- PgZero  
- (Windows) PowerShell ou terminal do VS Code  

📁 Estrutura de pastas (padrão PgZero)
arduino
Copiar código
<details>
  <summary><b>📁 Estrutura de pastas</b></summary>

<pre>
Python_Game_Project/
├─ game.py
├─ images/                 # sprites (PNG)
│  ├─ hero_idle_0.png
│  ├─ hero_idle_1.png
│  ├─ hero_walk_0.png
│  ├─ hero_walk_1.png
│  ├─ enemy_0.png
│  └─ enemy_1.png
├─ sounds/                 # efeitos (OGG/WAV)
│  ├─ coin.ogg
│  └─ hit.ogg
├─ music/                  # música de fundo (OGG)
│  └─ bgm.ogg
└─ demo/                   # vídeo de demonstração
   └─ gameplay.mp4
</pre>
</details>



▶️ Como rodar
No terminal dentro da pasta do projeto:

Windows

powershell
Copiar código
pgzrun game.py
macOS/Linux

🎮 Controles
## Menu

# Clique nos botões ou tecle Enter (Start)

Jogo

Setas: mover o herói

Encostar em um inimigo → Game Over

Game Over

Enter: reiniciar

Esc: voltar ao menu

## Música

# Botão Music ON/OFF no menu

 Como trocar sprites/sons (rápido)
Sprites do herói (images/): substituo por PNGs 32×32 (ou 48×48) mantendo os nomes:

hero_idle_0.png, hero_idle_1.png (parado)

hero_walk_0.png, hero_walk_1.png (andando)

# Inimigo:

enemy_0.png, enemy_1.png (ciclo simples)

# Áudio:

music/bgm.ogg (loop)

sounds/coin.ogg e sounds/hit.ogg (efeitos)

##  Dica: Assets CC0 fáceis: Kenney.nl, OpenGameArt.org, itch.io.

 Checklist do edital (conformidade)
 Bibliotecas: pgzero, random, Rect (da pygame)

 # Menu clicável: Start / Music ON-OFF / Exit

  Música e sons: bgm.ogg + efeitos coin.ogg / hit.ogg

  Inimigos perigosos: 3, patrulhando áreas com lógica própria

  Classes e animação: Hero, Enemy, AnimatedSprite (idle/walk)

  Nomes e estilo: inglês, estrutura simples, PEP8 básica

  Fluxo lógico: menu → jogo → game over → reinício



 ## Demonstração
 
 Clique na pasta #demo anexei um arquivo vídeo para assistir ao gameplay, mostrando o jogo em funcionamento




Autor:  Ocante António Ié
