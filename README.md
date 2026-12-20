<!-- project-directory-status -->
<div align="center">

[![Maintained (low priority)](https://img.shields.io/endpoint?style=for-the-badge&url=https%3A%2F%2Fraw.githubusercontent.com%2Fkattcrazy%2Fkattcrazy%2Fmain%2Fbadges%2FTuya-Unsupported-Sensors.json)](https://github.com/kattcrazy/kattcrazy/blob/main/PROJECT-DIRECTORY.md)

</div>
<!-- /project-directory-status -->

# Tuya Unsupported Sensors

**This integration will continue to support already mapped devices and datapoints.**
I will be working towards a future where the Home Assistant community doesn't need this integration because devices are be supported in Tuya Quirks. This means I will not be taking any new device requests. See below for information about Tuya Quirks.

## Tuya Quirks as of 2026.5.0
Home Assistant core release 2026.5.0 introduced an exciting feature called Tuya device 'quirks', aka datapoint mapping files. Quirks enable users to edit/add/remove/map datapoints so that they are supported in the core HA integration- meaning it will then also work for everyone else who has that device. 

**To help with the creation and collection of device quirks for the community, please help out by doing the below instructions for any devices that are missing entities when using the core Tuya integration.**

You can put all the below info in an issue in [tuya-device-handlers](https://github.com/home-assistant-libs/tuya-device-handlers/issues), NOT THIS REPO, where the amazing contributors will help build a quirk file. Once you've tested the quirk and confirmed it works, a pull request can be created and hopefully merged to be used in the next core release. Then, you -and others- be able to natively see/control entities for that device using the core integration!

### Contribute details for a quirk
Make an issue (template Feature Request) in the issues tab of [tuya-device-handlers](https://github.com/home-assistant-libs/tuya-device-handlers/issues) with the following debugging responses.

#### Tuya Dev Debug  (don't have an account? see [tutorial](https://github.com/kattcrazy/Tuya-Unsupported-Sensors#tuya-developer-api))
1. Go to https://platform.tuya.com/ > cloud > project management > open project > devices
2. Find your device and copy its ID
3. Go to https://platform.tuya.com/cloud/explorer > device control > query properties
4. Paste your device's ID and submit

When sharing this, please don't share the request url as it contains sensitive parameters.

#### Home Assistant Diagnostics
1. Go the the **core** Tuya integration in your installation- **not** this intergration
2. Navigate to your unsupported device
3. Click download diagnostics
4. Paste the diagnostics in the issue (don't upload the file if possible)

### Testing a quirk

1. Make the folder `<config>/tuya_quirks/` in your Home Assistant directory
2. Place the provided quirk file in that location, keeping the name the same 
3. Reload the core Tuya intergration
4. Check your device for entities and confirm if they are correct

### Tuya Developer API
Follow [this guide](https://github.com/azerty9971/xtend_tuya/blob/v4.2.4/docs/cloud_credentials.md) until step 5 to see how to set up the API credentials
> Thanks to [@azerty9971](https://github.com/azerty9971) for the thorough guide

## What if I can't be bothered to make a quirk and help others?

Use this integration I guess! **However, be aware I won't be adding support for extra devices and datapoints that aren't already working here.**

Tuya Unsupported Sensors creates devices & entities for sensors otherwise unsupported by the main tuya/smart life intergration. Unlike Tuya Local and Local Tuya, this uses the cloud-based API.

**Sensors will be READ ONLY,** as manging read-write entities far exceeds my/AI's skill level.

| Core Tuya | Tuya Unsupported Sensors |
|-----------|--------------------------|
| ![Unsupported](images/Unsupported.png) | ![Supported](images/Supported.png) |

## Install

<a href="https://my.home-assistant.io/redirect/hacs_repository/?owner=kattcrazy&category=intergration&repository=tuya-unsupported-sensors" target="_blank" rel="noreferrer noopener"><img src="https://my.home-assistant.io/badges/hacs_repository.svg" alt="Open your Home Assistant instance and open a repository inside the Home Assistant Community Store." /></a>

See [tutorial](https://github.com/kattcrazy/Tuya-Unsupported-Sensors#tuya-developer-api) if you don't already have an API key.

## Troubleshooting

### Trouble finding devices/incorrect API key

- Has your API key expired?
- Have you followed the steps above?

### Trouble finding devices

- Do you have devices in your Smart Life/Tuya app/account?
- Have you followed the steps above?

### No entities in a device/unsupported/missing data

I will not be adding new devices or datapoints as I would like to encourage the use of quirks which benefit the whole community. 

### Error 1010 (Token Invalid)

Tuya API access tokens expire after the lifetime Tuya returns (usually about 2 hours). The integration refreshes the token before expiry, and retries once if Tuya still rejects it. If the issue persists, verify your API credentials are correct and create an issue containing your logs.

### Sensors updating too slowly or rate limit errors

Please calculate your minimum update interval using the following equation to avoid rate limiting or running out of api calls. ` 99.69 x Number of Devices = Minimum update interval `

### Discovery_failed error

There are two possible causes. One, you are using the wrong datacenter. Two, your Iot Core free trial has expired and you need to extend it. To check, do the following.

1. Download and run [Datacenter_test.py](https://github.com/kattcrazy/tuya_unsupported_sensors/blob/main/Datacenter_test.py). It will ask for your Tuya API details and then return the results of each different datacenter.
2. If there is a working datacenter, that's the one that your Tuya API Project needs to use. If your API project not using that, please remake your Tuya cloud project following [these](https://github.com/kattcrazy/tuya_unsupported_sensors?tab=readme-ov-file#tuya-developer-api) steps.
3. If all the datacenters fail, look for one that says "No permissions. Your subscription to cloud development plan has expired". To renew your Tuya IoT Core (which is what you need for this), go to https://www.tuya.com/vas/commodity/IOT_CORE_V2 and click "Buy now". It'll take you to a page where there should be a button to apply for a extension. I use the following details or similar when applying, and so far I haven't been denied.

![extension_details](https://github.com/user-attachments/assets/237517d8-7ff2-4e69-bdf3-70a3c7fe6195)

## License

This project uses the [GNU General Public License v3.0](https://www.gnu.org/licenses/gpl-3.0.html). See [LICENSE](LICENSE) for the full legal text. In short: you can use, change, and share it freely. If you distribute a modified version, you must offer it under the same license and share the source too, so the work (and its derivatives) stay open. You cannot take this code, tweak it, and ship it as a closed product.

## About
Fun fact, this was my first-ever GitHub repo, and my first HA integration. It was originally a python script!

If this helps you out a heap or you appreciate my work, consider supporting me [here](https://kattcrazy.nz/product/support-me/) :)
