Interactive Page Build
Purpose and activation
Use this when a page needs to respond to the visitor: menus, tabs, a calculator, a simple quiz, a filter or a form. It turns the design in web-page-design into working plain code that loads quickly and keeps working when something goes wrong.

1. Keep it plain
    • Use plain HTML for structure, CSS for looks and a small amount of JavaScript for behavior.
    • No build tools, no frameworks and no external accounts unless the owner approves them. A single folder of files that opens in any browser is the goal.
    • Load scripts at the end of the page or with the defer attribute.

2. Build in order
    • Write the HTML first so the page reads correctly with no CSS or JavaScript.
    • Add CSS for layout and the phone-first breakpoints.
    • Add JavaScript last, and make each interaction an enhancement, not a requirement.

3. Keyboard and screen readers
    • Use real buttons and links. Do not make a clickable div.
    • Every interactive control must work with the keyboard and show focus.
    • Announce changes that happen on screen with an ARIA live region when content updates without a page change.

4. Forms and data
    • Validate on the device and again on the server before anything is saved or charged.
    • Never store payment details in the page. Send them to the payment provider's own hosted form.
    • Tell the visitor clearly when a submission succeeded or failed.

5. Speed and failure
    • Keep images compressed and sized. Avoid large libraries for small effects.
    • If a script fails, the core content and the main action must still work.

6. Test before done
    • Test every interaction once on a phone and once on a desktop.
    • Turn off JavaScript and confirm the main content still reads.
    • Report the tests that ran. A test that did not run is not a pass.
