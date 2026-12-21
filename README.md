# chromeTheme
Chrome theme made for fun.

## Amber
<a href="https://chromewebstore.google.com/detail/amber/nbhpeffnfiphiihjoklhegkpdecdoael" target="_blank">![Users](https://img.shields.io/chrome-web-store/users/nbhpeffnfiphiihjoklhegkpdecdoael.svg "Current version on the Chrome Web Store")</a>
<a href="https://chromewebstore.google.com/detail/amber/nbhpeffnfiphiihjoklhegkpdecdoael" target="_blank">![Rating on the Chrome Web Store](https://img.shields.io/chrome-web-store/rating/nbhpeffnfiphiihjoklhegkpdecdoael.svg "Rating on the Chrome Web Store")</a>

[Download on Chrome Store](https://chromewebstore.google.com/detail/amber/nbhpeffnfiphiihjoklhegkpdecdoael)

![alt text](amber.jpg)

## Whisper

<a href="https://chromewebstore.google.com/detail/whisper/fkcklehnhdmopkajffanjcpmagdhgahk" target="_blank">![Users](https://img.shields.io/chrome-web-store/users/fkcklehnhdmopkajffanjcpmagdhgahk.svg "Current version on the Chrome Web Store")</a>
<a href="https://chromewebstore.google.com/detail/whisper/fkcklehnhdmopkajffanjcpmagdhgahk" target="_blank">![Rating on the Chrome Web Store](https://img.shields.io/chrome-web-store/rating/fkcklehnhdmopkajffanjcpmagdhgahk.svg "Rating on the Chrome Web Store")</a>

[Download on Chrome Store](https://chromewebstore.google.com/detail/whisper/fkcklehnhdmopkajffanjcpmagdhgahk)

![alt text](whisper.jpg)


## Totoro Dark

<a href="https://chromewebstore.google.com/detail/totoro-night/apadiemnecnphgckmocgpgpfalgndekj" target="_blank">![Users](https://img.shields.io/chrome-web-store/users/apadiemnecnphgckmocgpgpfalgndekj.svg "Current version on the Chrome Web Store")</a>
<a href="https://chromewebstore.google.com/detail/totoro-night/apadiemnecnphgckmocgpgpfalgndekj" target="_blank">![Rating on the Chrome Web Store](https://img.shields.io/chrome-web-store/rating/apadiemnecnphgckmocgpgpfalgndekj.svg "Rating on the Chrome Web Store")</a>

[Download on Chrome Store](https://chromewebstore.google.com/detail/totoro-night/apadiemnecnphgckmocgpgpfalgndekj)

![alt text](totoro_dark.jpg)

## Building

Each theme folder (`amber/`, `whisper/`, `totoro_dark/`) is an unpacked
Manifest V3 theme. To try one, open `chrome://extensions`, turn on Developer
mode and choose **Load unpacked**.

```bash
scripts/validate.py      # check every manifest against the keys Chrome accepts
scripts/package.sh       # build upload-ready zips in dist/
```

Bump `version` in the theme's `manifest.json` before uploading a new zip to
the Chrome Web Store developer dashboard.
