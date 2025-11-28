<!-- markdownlint-disable -->
<div align="center">

# Template de Projeto para Raspberry Pi Pico W

Template moderno em C++ para projetos com Raspberry Pi Pico W e estrutura CMake modular

</div>

<div align="center">
  <a href="https://cplusplus.com/"><img alt="Made with C++" src="https://img.shields.io/badge/made_with-c%2B%2B-blue?style=for-the-badge&labelColor=ef4041&color=c1282d" height="30"></a>
  <a href="https://www.raspberrypi.com/products/raspberry-pi-pico/"><img alt="Built for Pico W" src="https://img.shields.io/badge/built_for-pico_w-blue?style=for-the-badge&labelColor=c51a4a&color=a1174e" height="30"></a>
  <a href="https://en.wikipedia.org/wiki/Embedded_system"><img alt="Built for Embedded Devices" src="https://img.shields.io/badge/built_for-embedded_devices-blue?style=for-the-badge&labelColor=adec37&color=27a744&link=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2FEmbedded_system" height="30"></a>
</div>
<!-- markdownlint-restore -->

## 📑 Sumário

- [📑 Sumário](#-sumário)
- [📁 Estrutura de pastas](#-estrutura-de-pastas)
- [⚙️ Pré-requisitos](#️-pré-requisitos)
  - [🔧 Configuração do Pico SDK](#-configuração-do-pico-sdk)
  - [🛠️ Picotool](#️-picotool)
- [🔨 Compilação](#-compilação)
- [🚀 Execução](#-execução)
- [🧪 Testes](#-testes)
- [💄 Estilo de código](#-estilo-de-código)
  - [🎨 Formatação](#-formatação)
  - [🚨 Linter](#-linter)
- [🛠️ Desenvolvimento em WSL](#️-desenvolvimento-em-wsl)
- [📝 Configuração](#-configuração)
- [👥 Contribuindo](#-contribuindo)
  - [💬 Mensagens de commit](#-mensagens-de-commit)

## 📁 Estrutura de pastas

- **cmake/** - Funções modulares do CMake (validação de config, utilitários, targets).
- **config/** - Configuração de hardware (pinos, constantes).
- **include/** - Arquivos de cabeçalho para definições de classes.
- **src/** - Arquivos fonte para implementações e executável principal.
- **tests/** - Executáveis de teste com targets de flash independentes.

## ⚙️ Pré-requisitos

Instale as dependências necessárias:

```bash
sudo apt install cmake make gcc-arm-none-eabi clang-format clang-tidy
```

### 🔧 Configuração do Pico SDK

Clone o Pico SDK com os submódulos:

```bash
git clone --recurse-submodules https://github.com/raspberrypi/pico-sdk.git ~/pico/pico-sdk
```

Configure a variável de ambiente do SDK no seu shell (`~/.bashrc`, `~/.zshrc`):

```bash
export PICO_SDK_PATH=$HOME/pico/pico-sdk
```

### 🛠️ Picotool

Compile e instale o picotool para fazer flash:

```bash
git clone https://github.com/raspberrypi/picotool.git ~/pico/picotool
cd ~/pico/picotool
mkdir build && cd build
cmake ..
make -j
sudo make install
```

Atualize o `PICOTOOL_PATH` em `cmake/config_validation.cmake` se usar um caminho personalizado.

## 🔨 Compilação

Crie um diretório de build e configure o projeto:

```bash
mkdir build && cd build
cmake ..
```

Compile o projeto:

```bash
make -j
```

A compilação gera arquivos `.uf2` prontos para fazer flash.

## 🚀 Execução

Faça flash do executável principal no seu Pico W:

```bash
make flash
```

Este comando irá:
1. Reiniciar o Pico W em modo BOOTSEL (se conectado)
2. Fazer flash do firmware usando picotool
3. Reiniciar o dispositivo automaticamente

Se o projeto ainda não foi compilado, ele compilará automaticamente antes do flash.

Para usuários WSL, o processo de flash gerencia automaticamente o attach/detach do dispositivo USB via `usbipd`.

Abra o monitor serial para visualizar a saída:

```bash
make serial
```

## 🧪 Testes

Compile e faça flash de testes individuais:

```bash
make test_led -j
make flash_test_led
```

Testes disponíveis:
- `test_led` - Teste de padrões de blink do LED
- `test_serial` - Teste de saída serial

Compile todos os testes de uma vez:

```bash
make test_all -j
```

## 💄 Estilo de código

### 🎨 Formatação

Formate todo o projeto usando clang-format:

```bash
make format
```

As regras de formatação estão definidas em `.clang-format`.

### 🚨 Linter

Execute o clang-tidy para verificar a qualidade do código:

```bash
make lint
```

Corrija problemas de lint automaticamente:

```bash
make lint_fix
```

As regras de lint estão configuradas em `.clang-tidy`, adaptadas para desenvolvimento C++ embarcado.

## 🛠️ Desenvolvimento em WSL

Se estiver desenvolvendo no Windows com WSL, instale o [usbipd](https://github.com/dorssel/usbipd-win) no Windows:

```powershell
winget install usbipd
```

Encontre seu Pico W em modo BOOTSEL:

```powershell
usbipd list
```

Faça bind do dispositivo (execute uma vez como Administrador):

```powershell
usbipd bind --busid <BUSID>
```

Atualize `USBIPD_BUSID` em `cmake/config_validation.cmake` com o bus ID do seu dispositivo.

Os targets de flash e serial farão attach/detach do dispositivo USB automaticamente quando necessário.

## 📝 Configuração

As configurações do projeto podem ser customizadas em `cmake/config_validation.cmake`:

- `PICO_BOARD` - Placa alvo (`pico`, `pico_w`, `pico2`)
- `CMAKE_BUILD_TYPE` - Tipo de build (`Release`, `Debug`, `RelWithDebInfo`)
- `ENABLE_USB_STDIO` - Habilitar saída serial USB
- `ENABLE_UART_STDIO` - Habilitar saída serial UART
- `FLASH_WSL_MODE` - Habilitar integração com usbipd no WSL
- `USBIPD_BUSID` - Bus ID USB para modo WSL
- `PICOTOOL_PATH` - Caminho para o executável do picotool

Configurações específicas de hardware (pinos, constantes) estão em `config/target.hpp`.

## 👥 Contribuindo

### 💬 Mensagens de commit

- Escreva em inglês
- Use o tempo presente ("Add feature" não "Added feature")
- Use o modo imperativo ("Move cursor to..." não "Moves cursor to...")
- Siga [Conventional Commits](https://www.conventionalcommits.org/)
- Mantenha mensagens concisas e em uma linha

Exemplos:
- `feat: add accelerometer driver`
- `fix: correct LED pin configuration`
- `docs: update build instructions`
- `refactor: simplify cmake structure`

---

A estrutura deste projeto foi altamente inspirada no [MicrasFirmware](https://github.com/Team-Micras/MicrasFirmware).
