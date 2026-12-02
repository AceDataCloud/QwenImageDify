<!-- Generated from README.md by AceDataCloud/Index plans/plugin-readme-audit/render_channel_readmes.py. -->

# Qwen Image for Dify: step-by-step guide

Generate one Qwen Image picture. This guide takes you from your first API key to the result in a Dify Workflow. Workflow screenshots use Dify CE 1.20.0 in English and synthetic responses in an isolated test environment; they do not show a real generation. Credential screenshots may show an older interface, and controls may move in other versions.

[Read in Simplified Chinese](README_zh_Hans.md) · [API and pricing](https://platform.acedata.cloud/models?utm_source=github&utm_medium=referral&utm_campaign=evergreen&utm_content=qwenimagedify_readme_pricing)

## 1. Install the correct plugin

Open [Qwen Image by acedatacloud](https://marketplace.dify.ai/plugin/acedatacloud/qwen-image) in Dify Marketplace. Check the author is **acedatacloud**, choose **Install**, and select your Dify workspace. In your Dify workspace, open **Integrations → Tools → Tool Plugin** and select **Qwen Image**. Its card should say **From Marketplace**. The image below shows an isolated local-package fixture; Marketplace may still show an older version.

If your Dify server cannot open Marketplace, ask its administrator to enable outbound access and plugin installation. The plugin needs HTTPS to `api.acedata.cloud`.

![Installed plugin in Dify](https://raw.githubusercontent.com/AceDataCloud/QwenImageDify/4b68fc102c838a512d5fba87a4e63152514cee9b/_assets/tutorial/01-installed.jpg)

## 2. Get an API key with the correct access

1. Sign in at [Ace Data Cloud → Applications](https://platform.acedata.cloud/console/applications?utm_source=github&utm_medium=referral&utm_campaign=evergreen&utm_content=qwenimagedify_readme_api_key).
2. Find **General application**. Its API key can access multiple services your account is entitled to use. A service-specific key is limited to that service. For this tutorial, check **Qwen Image** access and current pricing/balance before generating.
3. If the **General application** card shows no key, select **Create API Key** first. Then click the copy icon marked **1** below to reuse the selected key. To create a separate Dify key, click **Manage Keys** marked **2**, then **Create**.

![Copy an existing API key or open Manage Keys](https://raw.githubusercontent.com/AceDataCloud/QwenImageDify/451358bb459ab3e601d729e07438d145d5915da1/_assets/tutorial/get-api-key-en.png)

4. For a separate key created through **Manage Keys**, give it a name, such as `Dify tutorial`. Set expiration and usage/API restrictions only as needed, then click **Create**. Return to the key list or application card and copy the key. If **Allowed APIs** is enabled, include both the generation and task-query APIs used here: `/qwen-image/images`, `/qwen-image/tasks`.

![Create an optional separate key](https://raw.githubusercontent.com/AceDataCloud/QwenImageDify/451358bb459ab3e601d729e07438d145d5915da1/_assets/tutorial/create-api-key-en.png)

Copy only the token string. Do not add `Bearer `, quotation marks, or the screenshot's redacted characters. A platform management token (for example, a `platform-...` token) is not the generation API key this plugin expects. Confirm service access and a sufficient balance before the first run.

## 3. Authorize Qwen Image in Dify

1. Open **Integrations → Tools → Tool Plugin → Qwen Image**.
2. Click **API Key Authorization Configuration**. If an authorization already exists, click **1 Authorization** first, then the configuration button.
3. Enter an **Authorization Name**, such as `Ace Data Cloud`, and paste the copied token into **Ace Data Cloud Bearer Token**.
4. Choose who may use the credential and click **Save**. Never put a key in a prompt or workflow export.

![Dify tool authorization dialog](https://raw.githubusercontent.com/AceDataCloud/QwenImageDify/451358bb459ab3e601d729e07438d145d5915da1/_assets/tutorial/02-authorize.png)

## 4. Build your first Workflow

Open **Studio → Create → Create from Blank → Workflow**, name it, and create this path by dragging from each node's right connector to the next node:

**Start → Qwen Image 3 → Qwen Image Retrieve Task → Output**.

Use the **+** button to add a **Tool**, select this plugin, and choose the exact action above. Rename the generation node **Qwen Image** and the query node **Retrieve completed task** to match the screenshots. Leave Start inputs empty for this fixed first example. Keep **Retry on Failure** off on the generation node.

![Workflow connections](https://raw.githubusercontent.com/AceDataCloud/QwenImageDify/4b68fc102c838a512d5fba87a4e63152514cee9b/_assets/tutorial/03-workflow.jpg)

Select **Qwen Image 3** and set these fields. Leave unmentioned optional fields empty.

| Dify field | First-run value |
|---|---|
| Model (`model`) | `qwen-image-3.0` |
| Size (`size`) | `1024*1024` |
| Count (`n`) | `1` |
| Watermark (`watermark`) | `false` |

**Prompt** (`prompt`):

```text
A single blue paper sphere on a cream background, studio product photograph, no text.
```

Use the literal size `1024*1024` with an asterisk. To edit, keep the same tool and add **Image URLs** as a JSON array of accessible HTTPS references. The screenshot uses a synthetic prompt; use the example above for a real request.

![Fill the generation or search parameters](https://raw.githubusercontent.com/AceDataCloud/QwenImageDify/4b68fc102c838a512d5fba87a4e63152514cee9b/_assets/tutorial/03-configure.jpg)

## 5. Wait for the same task and map the result

Select **Qwen Image Retrieve Task**. In **Task ID**, click the variable picker (or type `/`) and choose **Qwen Image → task_id**. It must be the output variable from the generation node, not its name typed as plain text. Set **Wait up to seconds** to `240`; leave Trace ID empty for this example. The isolated screenshot uses `0` for an immediate fixture response.

![Task ID variable binding](https://raw.githubusercontent.com/AceDataCloud/QwenImageDify/4b68fc102c838a512d5fba87a4e63152514cee9b/_assets/tutorial/04-task-id.jpg)

Select **Output**, click **+** to add output fields, and choose the variables below from **Retrieve completed task**:

| Output name | Select from query node | Type |
|---|---|---|
| status | status | String |
| success | success | Boolean |
| task_id | task_id | String |
| media_urls | media_urls | Array[String] |

![Map the query outputs](https://raw.githubusercontent.com/AceDataCloud/QwenImageDify/4b68fc102c838a512d5fba87a4e63152514cee9b/_assets/tutorial/05-output.jpg)

Click **Test Run → Start Run**. Generation may finish before the bounded wait expires; otherwise `status=pending` is normal. **Do not rerun the whole workflow while it is pending**, because that submits a new generation. Copy its task ID and create a separate **Start → Qwen Image Retrieve Task → Output** workflow with that ID and a wait of 0 or 240. Query the same ID until `status=succeeded` and `success=true`; then open the links in `media_urls`. A green Dify workflow alone is not proof that the service task finished.

## 6. Check the expected output

A completed result has this shape (the URL below illustrates the field; use your own returned URL):

```json
{
  "status": "succeeded",
  "success": true,
  "media_urls": [
    "https://.../result.png"
  ]
}
```

![Synthetic Dify fixture result](https://raw.githubusercontent.com/AceDataCloud/QwenImageDify/4b68fc102c838a512d5fba87a4e63152514cee9b/_assets/tutorial/06-result.jpg)

This screenshot uses a synthetic fixture, not a real API result. The example.invalid URL is not a generated image; use the URL returned by your own completed task.

## Troubleshooting

| What you see | What to do |
|---|---|
| Authorization fails / 401 or 403 | Copy the full API token, remove `Bearer `, check service access, balance, expiration and Allowed APIs. |
| Invalid parameter / 400 | Copy the exact example model, action, resolution and JSON shape. Do not combine unrelated action fields. |
| `pending` or an empty media list | Query the same task ID again. Never regenerate just to poll. |
| HTTP 429 | Wait, reduce concurrency and check service limits; do not enable automatic paid retries. |
| Timeout / 5xx / failed task | Inspect the original task or request history before resubmitting. Contact support with task/trace ID, never your key. |
| Media link will not load | Check the task is terminal and the returned link is accessible from the Dify server/browser. |

[Download the ready-to-import workflow](https://github.com/AceDataCloud/QwenImageDify/raw/refs/heads/main/docs/quickstart.dify.yml). Import it in Studio, then configure your own key; the file contains no credentials and includes additional optional outputs.

## Privacy, cost and support

The free plugin sends your chosen inputs and token to `api.acedata.cloud`; API calls follow current service pricing. Keys stay in Dify credential storage. See [Privacy](https://github.com/AceDataCloud/QwenImageDify/blob/main/PRIVACY.md). Only submit content you have permission to process.

[Source](https://github.com/AceDataCloud/QwenImageDify) · [Report a problem](https://github.com/AceDataCloud/QwenImageDify/issues) · dev@acedata.cloud · [Advanced capabilities](https://github.com/AceDataCloud/QwenImageDify/blob/main/CAPABILITIES.md). Development and test evidence live in the source repository, separate from this first-run guide.
