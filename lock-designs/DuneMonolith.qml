// Dune - Sandstorm — Centered Brutalist Monolith Lockscreen Design
// Built for Omarchy Lockscreen Explorer (io.github.sirjul1337.lock-explorer).
// Features a centered wide-tracked cinema title & clock over dark Obsidian Basalt
// (#14110f) and bronze architectural borders with crisp 1px Spice Amber (#d98c3f)
// inner hairline rule, geometric corner ticks, date, and live weather readout.
// Edit here or with:
//   omarchy-shell lock editDesign my-dunemonolith
import QtQuick
import QtQuick.Effects
import Quickshell
import qs.Commons
import "../plugins/io.github.sirjul1337.lock-explorer/designs"

DesignBase {
  id: lock
  inputItem: field.input
  chromeRadius: 3

  // Dune - Sandstorm — Arrakis Obsidian & Spice Palette
  readonly property color obsidianBasalt: "#14110f"
  readonly property color deepShadow: "#0b0908"
  readonly property color darkBronze: "#2c2219"
  readonly property color sietchStone: Qt.rgba(29 / 255, 24 / 255, 20 / 255, 0.90)
  readonly property color cardScrim: Qt.rgba(20 / 255, 17 / 255, 15 / 255, 0.88)
  readonly property color inputFill: Qt.rgba(20 / 255, 17 / 255, 15 / 255, 0.92)
  readonly property color shadowBasalt: Qt.rgba(7 / 255, 5 / 255, 4 / 255, 0.94)
  readonly property color sunSand: "#e6d8c3"
  readonly property color sandCream: "#f0e4d2"
  readonly property color boneParchment: "#f7efe2"
  readonly property color spiceAmber: "#d98c3f"
  readonly property color horizonGold: "#f0b35e"
  readonly property color weatheredSandstone: "#75685b"
  readonly property color warmSandstone: "#9c8770"
  readonly property color terracotta: "#b0432a"
  readonly property color brightTerracotta: "#d15a3e"

  readonly property string displayFont: {
    var fams = Qt.fontFamilies()
    var preferred = [
      "Montserrat",
      "Bahnschrift",
      "Bodoni MT",
      "Garamond",
      "Adwaita Sans"
    ]
    for (var i = 0; i < preferred.length; i++) {
      if (fams.indexOf(preferred[i]) !== -1) return preferred[i]
    }
    return Style.font.family
  }

  readonly property string monoFont: {
    var fams = Qt.fontFamilies()
    var preferred = ["JetBrainsMono Nerd Font", "Adwaita Mono", "Liberation Mono", "DejaVu Sans Mono"]
    for (var i = 0; i < preferred.length; i++) {
      if (fams.indexOf(preferred[i]) !== -1) return preferred[i]
    }
    return "monospace"
  }

  property bool useImperial: true

  function parseWeatherUnit(jsonText) {
    try {
      var cfg = JSON.parse(jsonText)
      if (cfg && Array.isArray(cfg.plugins)) {
        for (var i = 0; i < cfg.plugins.length; i++) {
          var p = cfg.plugins[i]
          if (p && p.id === "io.github.sirjul1337.lock-explorer" && typeof p.weatherUnit === "string") {
            var pu = p.weatherUnit.toLowerCase()
            if (pu === "metric" || pu === "c") return false
            if (pu === "imperial" || pu === "f") return true
          }
        }
      }
      var layout = cfg && cfg.bar && cfg.bar.layout
      if (layout && typeof layout === "object") {
        var zones = Object.keys(layout)
        for (var z = 0; z < zones.length; z++) {
          var list = layout[zones[z]]
          if (!Array.isArray(list)) continue
          for (var j = 0; j < list.length; j++) {
            var entry = list[j]
            if (entry && entry.id === "omarchy.weather" && typeof entry.unit === "string") {
              var u = entry.unit.toLowerCase()
              if (u === "metric") return false
              if (u === "imperial") return true
            }
          }
        }
      }
    } catch (e) {}
    return true
  }

  CappedFile {
    path: Quickshell.env("HOME") + "/.config/omarchy/shell.json"
    maxBytes: 65536
    onLoaded: lock.useImperial = lock.parseWeatherUnit(text())
  }

  LiveWeather {
    id: weather
    lock: lock
  }

  readonly property string weatherTemp: weather.current
    ? (lock.useImperial ? weather.current.temp_F + "°F" : weather.current.temp_C + "°C")
    : ""
  readonly property string weatherDisplay: weatherTemp.length > 0
    ? (weather.condition.length > 0 ? weatherTemp + "  //  " + weather.condition.toUpperCase() : weatherTemp)
    : ""

  readonly property bool activeInput: lock.authenticatingPassword || lock.passwordText.length > 0

  // 1. Active Dune - Sandstorm wallpaper with subtle desert-night vignette
  Wallpaper {
    anchors.fill: parent
    lock: lock
    blur: 0.10
    dim: 0.22
    contrast: 0.04
    vignette: true
    vignetteTop: 0.24
    vignetteMiddle: 0.04
    vignetteBottom: 0.30
  }

  MouseArea {
    anchors.fill: parent
    hoverEnabled: true
    onClicked: { lock.wakeRequested(); lock.forcePasswordFocus() }
    onPositionChanged: lock.wakeRequested()
  }

  // 2. Centered Brutalist Monolith Title & Clock Card
  Rectangle {
    id: monolithCard
    visible: !lock.hideTime
    anchors.horizontalCenter: parent.horizontalCenter
    anchors.bottom: authStack.top
    anchors.bottomMargin: Math.round(Math.max(36, Math.min(72, lock.height * 0.056)))
    width: Math.max(monolithCol.implicitWidth + 128, 520)
    height: monolithCol.implicitHeight + 68
    radius: 2
    color: lock.cardScrim
    border.width: 4
    border.color: lock.darkBronze
    clip: true

    // Crisp 1px Spice Amber inner hairline rule
    Rectangle {
      anchors.fill: parent
      anchors.margins: 8
      radius: 1
      color: "transparent"
      border.width: 1
      border.color: lock.withAlpha(lock.spiceAmber, 0.85)
    }

    // Geometric corner ticks in Dune Horizon Gold
    Rectangle { x: 14; y: 14; width: 14; height: 2; color: lock.horizonGold }
    Rectangle { x: 14; y: 14; width: 2; height: 14; color: lock.horizonGold }
    Rectangle { x: parent.width - 28; y: 14; width: 14; height: 2; color: lock.horizonGold }
    Rectangle { x: parent.width - 16; y: 14; width: 2; height: 14; color: lock.horizonGold }
    Rectangle { x: 14; y: parent.height - 16; width: 14; height: 2; color: lock.horizonGold }
    Rectangle { x: 14; y: parent.height - 28; width: 2; height: 14; color: lock.horizonGold }
    Rectangle { x: parent.width - 28; y: parent.height - 16; width: 14; height: 2; color: lock.horizonGold }
    Rectangle { x: parent.width - 16; y: parent.height - 28; width: 2; height: 14; color: lock.horizonGold }

    Column {
      id: monolithCol
      anchors.centerIn: parent
      spacing: 10

      // Wide-tracked cinema masthead strip
      Row {
        anchors.horizontalCenter: parent.horizontalCenter
        spacing: 14

        Rectangle {
          width: 28; height: 1
          anchors.verticalCenter: parent.verticalCenter
          color: lock.spiceAmber
        }

        Text {
          text: "D U N E  •  S A N D S T O R M"
          textFormat: Text.PlainText
          color: lock.spiceAmber
          font.family: lock.displayFont
          font.pixelSize: Math.round(Style.font.baseSize * 0.94)
          font.weight: Font.Medium
          font.letterSpacing: 4.5
        }

        Rectangle {
          width: 28; height: 1
          anchors.verticalCenter: parent.verticalCenter
          color: lock.spiceAmber
        }
      }

      // Ultra-wide tracked minimalist cinema clock in warm Sand Cream
      Text {
        anchors.horizontalCenter: parent.horizontalCenter
        text: lock.clock("HH:mm")
        textFormat: Text.PlainText
        color: lock.sandCream
        font.family: lock.displayFont
        font.pixelSize: Math.round(Style.font.baseSize * 7.8)
        font.weight: Font.Light
        font.letterSpacing: 16
        layer.enabled: true
        layer.effect: MultiEffect {
          shadowEnabled: true
          shadowColor: lock.shadowBasalt
          shadowBlur: 0.9
          shadowScale: 1.02
          shadowVerticalOffset: 3
        }
      }

      // 1px Spice Amber hairline rule with center diamond node
      Item {
        anchors.horizontalCenter: parent.horizontalCenter
        width: Math.min(monolithCard.width - 104, 380)
        height: 9

        Rectangle {
          anchors.verticalCenter: parent.verticalCenter
          width: parent.width
          height: 1
          color: lock.spiceAmber
        }

        Rectangle {
          anchors.centerIn: parent
          width: 6
          height: 6
          rotation: 45
          color: lock.horizonGold
        }
      }

      // Tracked Arrakis date line
      Text {
        anchors.horizontalCenter: parent.horizontalCenter
        topPadding: 2
        text: (lock.date("dddd") + "  •  " + lock.date("MMMM d, yyyy")).toUpperCase()
        textFormat: Text.PlainText
        color: lock.sunSand
        font.family: lock.monoFont
        font.pixelSize: Math.round(Style.font.baseSize * 1.12)
        font.weight: Font.DemiBold
        font.letterSpacing: 3.2
      }

      // Live weather readout
      Text {
        visible: lock.weatherDisplay.length > 0
        anchors.horizontalCenter: parent.horizontalCenter
        topPadding: 2
        text: lock.weatherDisplay
        textFormat: Text.PlainText
        color: lock.horizonGold
        font.family: lock.monoFont
        font.pixelSize: Math.round(Style.font.baseSize * 1.0)
        font.letterSpacing: 2.2
      }
    }
  }

  // 3. Centered Obsidian Basalt Password Field & Footer
  Column {
    id: authStack
    anchors.horizontalCenter: parent.horizontalCenter
    anchors.verticalCenter: parent.verticalCenter
    anchors.verticalCenterOffset: Math.round(lock.height * 0.16)
    spacing: 14

    PasswordField {
      id: field
      lock: lock
      anchors.horizontalCenter: parent.horizontalCenter
      width: 360
      height: 50
      radius: 2
      outlineThickness: 2
      showLockGlyph: false
      shakeOnFail: true
      textAlignment: TextInput.AlignHCenter
      placeholder: lock.tr("ENTER PASSCODE")
      color: lock.inputFill
      textColor: lock.horizonGold
      mutedColor: lock.weatheredSandstone
      accentColor: lock.horizonGold
      errorColor: lock.brightTerracotta
      outlineColor: lock.activeInput ? lock.horizonGold : lock.spiceAmber
      outlineErrorColor: lock.terracotta
    }

    Binding {
      target: field.input
      property: "color"
      value: field.revealed ? lock.boneParchment : lock.horizonGold
    }

    Text {
      anchors.horizontalCenter: parent.horizontalCenter
      opacity: lock.snapshotMode ? 0 : 1
      text: lock.failedAttempts > 0
        ? lock.tr(lock.failedAttempts === 1 ? "1 FAILED ATTEMPT" : "%1 FAILED ATTEMPTS").arg(lock.failedAttempts)
        : (lock.userName.toUpperCase() + "  //  ARRAKIS DEEP DESERT")
      textFormat: Text.PlainText
      color: lock.failedAttempts > 0 ? lock.brightTerracotta : lock.withAlpha(lock.warmSandstone, 0.92)
      font.family: lock.monoFont
      font.pixelSize: Math.round(Style.font.baseSize * 0.94)
      font.weight: Font.DemiBold
      font.letterSpacing: 3.2
      layer.enabled: true
      layer.effect: MultiEffect {
        shadowEnabled: true
        shadowColor: lock.shadowBasalt
        shadowBlur: 0.9
        shadowVerticalOffset: 2
      }
    }
  }
}
