Static Site Deploy
Purpose and activation
Use this when a finished static page or small site must go live on GitHub Pages or a similar free static host. It applies the staged-publish rules to a site.

1. Prepare in a staging copy
    • Build the site in a clean folder that holds only the public files: HTML, CSS, images and JavaScript. No private notes, keys, drafts or local configuration.
    • Check the folder contents before committing. Anything that looks like a secret, an account number or a personal address stops the deploy.

2. Get approval
    • Show the owner the exact files that will change and the public address they will appear at.
    • Publish only after a clear yes. Use the staged-publish skill for the approval wording.

3. Publish once
    • Commit with a clear message. Push to the branch the host publishes from.
    • Wait for the host's build to finish. A pushed change is not live until the build reports success.

4. Confirm the live result
    • Fetch the live address and confirm the expected content and status code.
    • Check the page on a phone-sized and a desktop-sized view.

5. Keep a rollback note
    • Record the commit that was live before the change, so the owner can restore it.
    • If the check fails, restore the previous commit and report the failure instead of making a second change in a hurry.

6. Report
    • Give the live address, the commit identifier and what was checked. Do not say "live" until the check has passed.
