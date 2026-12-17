// Dune - Sandstorm — Asymmetric Side-Aligned Sietch Lockscreen Design
// Built for Omarchy Lockscreen Explorer (io.github.sirjul1337.lock-explorer).
// Anchored bottom-left to mirror the offset typography column of even Dune - Sandstorm
// brutalist plates, keeping the framed Arrakis artwork completely unobstructed.
// Edit here or with:
//   omarchy-shell lock editDesign my-dunesietch
import QtQuick
import QtQuick.Effects
import Quickshell
import qs.Commons
import "../plugins/io.github.sirjul1337.lock-explorer/designs"

DesignBase {
  id: lock
  inputItem: field.input
  chromeRadius: 2

  readonly property int marginX: Math.round(Math.max(48, width * 0.052))
  readonly property int marginY: Math.round(Math.max(44, height * 0.062))
  readonly property int panelWidth: Math.min(420, Math.round(width * 0.31))

  // Dune - Sandstorm — Arrakis Obsidian & Spice Palette
  readonly property color obsidianBasalt: "#14110f"
  readonly property color darkBronze: "#2c2219"
  readonly property color sietchPanel: Qt.rgba(20 / 255, 17 / 255, 15 / 255, 0.87)
  readonly property color stoneGlass: Qt.rgba(29 / 255, 24 / 255, 20 / 255, 0.92)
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
    ? (weather.condition.length > 0 ? weatherTemp + "  •  " + weather.condition.toUpperCase() : weatherTemp)
    : ""

  readonly property bool activeInput: lock.authenticatingPassword || lock.passwordText.length > 0

  // 1. Crisp wallpaper presentation (minimal blur/dim so offset bronze plates shine)
  Wallpaper {
    anchors.fill: parent
    lock: lock
    blur: 0.02
    dim: 0.06
    contrast: 0.02
    vignette: true
    vignetteTop: 0.10
    vignetteMiddle: 0.02
    vignetteBottom: 0.24
  }

  MouseArea {
    anchors.fill: parent
    hoverEnabled: true
    onClicked: { lock.wakeRequested(); lock.forcePasswordFocus() }
    onPositionChanged: lock.wakeRequested()
  }

  // 2. Top-Left Minimal Spice Amber Status Indicator
  Row {
    anchors.left: parent.left
    anchors.top: parent.top
    anchors.leftMargin: lock.marginX
    anchors.topMargin: Math.round(lock.marginY * 0.78)
    opacity: lock.snapshotMode ? 0 : 1
    spacing: 10
    layer.enabled: true
    layer.effect: MultiEffect {
      shadowEnabled: true
      shadowColor: lock.shadowBasalt
      shadowBlur: 0.85
      shadowVerticalOffset: 2
    }

    Rectangle {
      width: 6
      height: 6
      rotation: 45
      anchors.verticalCenter: parent.verticalCenter
      color: lock.activeInput ? lock.horizonGold : lock.spiceAmber
    }

    Text {
      text: lock.fingerprintConfigured ? "󰆠" : "󰌾"
      textFormat: Text.PlainText
      color: lock.spiceAmber
      font.family: Style.font.family
      font.pixelSize: Style.font.subtitle
      anchors.verticalCenter: parent.verticalCenter
    }

    Text {
      text: lock.fingerprintConfigured
        ? lock.fingerprintHint(lock.tr("BIOMETRIC ARMED")).toUpperCase()
        : "SIETCH TABR  //  LOCKED"
      textFormat: Text.PlainText
      color: lock.withAlpha(lock.sandCream, 0.86)
      font.family: lock.monoFont
      font.pixelSize: Style.font.subtitle
      font.letterSpacing: 3.0
      anchors.verticalCenter: parent.verticalCenter
    }
  }

  // 3. Asymmetric Side-Aligned Sietch Typography & Auth Column
  Rectangle {
    id: sietchBlock
    anchors.left: parent.left
    anchors.bottom: parent.bottom
    anchors.leftMargin: lock.marginX
    anchors.bottomMargin: lock.marginY
    width: lock.panelWidth
    height: blockCol.implicitHeight + 48
    radius: 2
    color: lock.sietchPanel
    border.width: 3
    border.color: lock.darkBronze

    // Left vertical Spice Amber architectural spine
    Rectangle {
      anchors.left: parent.left
      anchors.top: parent.top
      anchors.bottom: parent.bottom
      anchors.margins: 5
      width: 2
      color: lock.spiceAmber
    }

    // Subtle 1px Spice Amber inner frame
    Rectangle {
      anchors.fill: parent
      anchors.margins: 5
      color: "transparent"
      border.width: 1
      border.color: lock.withAlpha(lock.spiceAmber, 0.30)
    }

    Column {
      id: blockCol
      anchors.left: parent.left
      anchors.right: parent.right
      anchors.verticalCenter: parent.verticalCenter
      anchors.leftMargin: 26
      anchors.rightMargin: 24
      spacing: 12

      // Eyebrow label
      Text {
        visible: !lock.hideTime
        text: "D U N E  •  S A N D S T O R M"
        textFormat: Text.PlainText
        color: lock.spiceAmber
        font.family: lock.displayFont
        font.pixelSize: Math.round(Style.font.baseSize * 0.88)
        font.weight: Font.Medium
        font.letterSpacing: 3.6
      }

      // Ultra-clean wide-tracked Sand Cream clock readout
      Text {
        visible: !lock.hideTime
        width: parent.width
        text: lock.clock("HH:mm")
        textFormat: Text.PlainText
        color: lock.sandCream
        font.family: lock.displayFont
        font.pixelSize: Math.round(Style.font.baseSize * 5.8)
        font.weight: Font.Light
        font.letterSpacing: 6
        minimumPixelSize: 28
        fontSizeMode: Text.HorizontalFit
        lineHeight: 0.94
        layer.enabled: true
        layer.effect: MultiEffect {
          shadowEnabled: true
          shadowColor: lock.shadowBasalt
          shadowBlur: 0.9
          shadowVerticalOffset: 3
        }
      }

      // 1px Spice Amber hairline rule
      Rectangle {
        visible: !lock.hideTime
        width: parent.width
        height: 1
        color: lock.withAlpha(lock.spiceAmber, 0.80)
      }

      // Date + live weather column
      Column {
        visible: !lock.hideTime
        spacing: 3

        Text {
          text: (lock.date("dddd") + "  //  " + lock.date("d MMM yyyy")).toUpperCase()
          textFormat: Text.PlainText
          color: lock.sunSand
          font.family: lock.monoFont
          font.pixelSize: Math.round(Style.font.baseSize * 1.02)
          font.weight: Font.DemiBold
          font.letterSpacing: 2.2
        }

        Text {
          visible: lock.weatherDisplay.length > 0
          text: lock.weatherDisplay
          textFormat: Text.PlainText
          color: lock.horizonGold
          font.family: lock.monoFont
          font.pixelSize: Style.font.bodySmall
          font.letterSpacing: 1.8
        }
      }

      // Obsidian Basalt password field
      PasswordField {
        id: field
        lock: lock
        width: parent.width
        height: 46
        radius: 2
        outlineThickness: 2
        showLockGlyph: true
        shakeOnFail: true
        textAlignment: TextInput.AlignLeft
        placeholder: lock.tr("Passcode")
        color: lock.stoneGlass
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

      // Subtle footer status indicator
      Row {
        width: parent.width
        spacing: 8
        opacity: lock.snapshotMode ? 0 : 1

        Rectangle {
          width: 12
          height: 1
          anchors.verticalCenter: parent.verticalCenter
          color: lock.failedAttempts > 0 ? lock.brightTerracotta : lock.spiceAmber
        }

        Text {
          text: lock.failedAttempts > 0
            ? lock.tr(lock.failedAttempts === 1 ? "1 FAILED ATTEMPT" : "%1 FAILED ATTEMPTS").arg(lock.failedAttempts)
            : (lock.userName.toUpperCase() + "  •  ENTER TO UNLOCK")
          textFormat: Text.PlainText
          color: lock.failedAttempts > 0 ? lock.brightTerracotta : lock.withAlpha(lock.sunSand, 0.78)
          font.family: lock.monoFont
          font.pixelSize: Style.font.bodySmall
          font.letterSpacing: 1.6
        }
      }
    }
  }
}
