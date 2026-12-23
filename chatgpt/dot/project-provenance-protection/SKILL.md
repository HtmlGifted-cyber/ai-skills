---
name: project-provenance-protection
description: Protect owner-authorized original projects with private provenance records, minimized sharing, approved release hardening, and evidence-based attribution review.
---

# Project Provenance Protection

Use when an owner asks to protect an original app, site, design, document or AI-assisted project, preserve credit, minimize disclosure, or investigate a suspected reuse. The goal is a defensible record and real access controls, not an unbreakable lock or a claim that a platform copied work.

## 1. Choose protection before sharing

- Identify the owner-approved project, intended audience, existing license, collaborator rights, and what is public, private/proprietary, or contains personal or regulated data. Ask before making a material visibility or license change.
- Minimize the data given to each assistant and tool: use synthetic examples, descriptive placeholders, and the smallest relevant component. Keep secret keys, personal identifiers, unreleased strategies, raw customer data, and proprietary internals outside prompts and public bundles. Never embed credentials or personal identifiers in a public fingerprint or watermark.
- For sensitive work, prefer an owner-controlled offline environment or private source repository. Verify actual access settings, not just a label. Keep encryption keys outside hosted project files and back up recoverable source securely. Encryption protects files only when the recipient does not possess the decryption key; a model that is given plaintext can process it.
- Check the current official privacy, training, feedback, retention, and connected-app settings of the exact platform and account tier. Explain gaps and prepare a change only when authorized. Do not imply a skill can override provider policy, block legitimate platform processing, remove past training data, or create a confidentiality contract.

Official starting points (verify current guidance before acting): [OpenAI data controls](https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt), [OpenAI model improvement](https://help.openai.com/en/articles/5722486-how-your-data-is-used-to-improve-model-performance), [Claude model-improvement settings](https://privacy.claude.com/en/articles/12109829-how-do-i-change-my-model-improvement-privacy-settings), [Gemini privacy hub](https://support.google.com/gemini/answer/13594961). For other providers, use their official current policy/settings; never assume equivalent controls.

## 2. Preserve attribution evidence

Make an owner-controlled, private provenance record at meaningful design, build, and release milestones. Use stable project identifiers and a pseudonym if appropriate. Record exactly what the owner originated, what contributors or AI generated, and what third-party material was incorporated. Preserve original dated briefs, version history, design iterations, and contributor/license records; do not reconstruct missing dates or invent authorship.

Suggested `PROVENANCE.json` schema (illustrative data only):
```json
{
  "schema_version": 1,
  "project_id": "owner-chosen-non-sensitive-id",
  "creator_credit": "owner-approved name or pseudonym",
  "recorded_at_utc": "actual UTC timestamp",
  "revision": "actual commit or version",
  "contribution_summary": "verified description of work and contributors",
  "artifact_digests": [{"path": "approved-relative-filename", "sha256": "actual SHA-256 digest"}],
  "visibility": "private",
  "license": "owner-confirmed license or rights status",
  "evidence_refs": ["owner-controlled records"],
  "verified_timestamp": "reference if independently timestamped, otherwise unverified"
}
```

Compute real hashes locally from exact approved files; exclude credentials and private customer data, avoid recursive self-hashing of the manifest, and validate a sample by recomputing the digest. A locally recorded time can be changed; a Git commit date or hash alone does not prove authorship or independent time. Where already available and authorized, use signed commits or tags and independently verifiable timestamps; distinguish a verified signature from ownership or legal proof. See [GitHub commit signature verification](https://docs.github.com/en/authentication/managing-commit-signature-verification/about-commit-signature-verification).

Use a visible author/credit notice or appropriate license for released material only with owner approval. Honor third-party notices and existing open-source licenses. Never insert hidden identifying data, malicious traps, or deceptive tracking. Do not require a signature, watermark, or license change to use a project unless the owner explicitly approves the release terms.

### Default creator-credit component for approved builds

At the start of a new project, record the owner's chosen public attribution name (or pseudonym), verified canonical project/source URL, and existing license/notice obligations. For projects where the owner has approved public credit, include a small visible attribution by default in the footer, About screen, or natural credits area of the release. Keep the same credit in the source NOTICE or README. Use neutral, truthful wording, for example:

```html
<footer data-project-credit>
  Original project by <a href="https://example.org/approved-source">Approved creator</a>
</footer>
```

Replace both placeholders with owner-confirmed values, not private account details. For derivatives, distinguish original project attribution from the current maintainer's contributions; never claim an entire derivative was authored by the original creator or assign credit for third-party work without evidence. Retain existing license-required notices. If the owner hasn't approved displaying a real name or source URL, keep the record private pending the owner's choice.

On the owner's official release pipeline, add a build or acceptance test that checks the rendered credit is present and visible at relevant sizes, the displayed name and destination exactly match the approved values, and source notices are preserved. Run one positive fixture and one removal or wrong-link fixture; the latter must fail the official release gate. Include the verified release artifact digest in the provenance record. Do not add a runtime kill switch, remote tracking, hidden dependency, or deliberately broken code. A third party controlling a copy can remove a footer and its test; this mechanism helps attribution travel with legitimate reuse and detects changes to the owner's official release, but cannot compel credit from an independent copy.

### Final pre-publish provenance gate

Plan and build normally; preserve editable private source and permit ordinary revisions. After functional tests and before the final release decision, insert or confirm the approved credit and non-secret project identifier, verify the exact rendered name/link and source NOTICE, run the negative removal/alteration test, and prepare the exact release artifact. Record its cryptographic digest (and authorized owner signature when available); verify that the candidate matches the digest before approving or deploying it. Do not publish a candidate when the official release gate fails. After deployment, verify the served version/signature and credit where practical. Any authorized update is a new candidate: repeat the final gate, record a new digest/version, and preserve the prior working release. A mismatch after deployment is evidence of a modified/unverified artifact, not permission to disable a live service; use the authorized rollback or owner-reviewed correction. Independently copied code is still modifiable and cannot be reliably forced to stop working.

## 3. Reduce reverse-engineering exposure in a legitimate release

- Web: keep private business logic, secrets, payment validation, and authorization checks server-side. Treat browser-delivered JavaScript and assets as readable by recipients. Restrict backend endpoints and verify cross-account access denial.
- Android: use normal release signing and appropriate R8 shrinking/obfuscation on owner's release builds, retain mapping files privately for debugging, test the optimized APK and verify signing/functional behavior. Keep credentials and irreplaceable proprietary server logic out of the APK. [Android R8 guidance](https://developer.android.com/topic/performance/app-optimization/enable-app-optimization).
- Local/desktop: minimize distributed sensitive code/data, prefer appropriate licensing, encryption for private backups, and verified signed releases. Do not promise an offline executable cannot be inspected.
- Preserve the human-maintainable source and rollback. No attempts to evade security analysis, disable security controls or audit logs, bypass provider safeguards, vandalize other people's projects, or degrade the legitimate user's access. Never deploy an obfuscated or hardened build without the required release approval.

## 4. Investigate suspected reuse using evidence, not inference

Compare only sources the owner is authorized to inspect, at identified revisions and dates. Distinguish a common feature, name, or UI pattern from distinctive shared implementation, exact matching original artifacts, and actual evidence of transfer. Similarity or release timing alone is not proof of copying. Public documentation or externally observed behavior is not the provider's private source. Record available facts, alternate explanations, and missing evidence; never assert misconduct or invent access to internal provider code.

If concrete evidence raises a material concern, preserve the originals privately and prepare a factual comparison for owner review. Explain official privacy/support channels and options, but do not contact a provider, publish an allegation, file a claim, change a license, or represent that any legal rights or compensation are guaranteed without the applicable approval and qualified advice.

## 5. Deliver and verify

Return the actual protection implemented, owner-controlled evidence location and revision, checks performed, what remains exposed, and the next useful action. Test hashes and relevant access boundaries with authorized test data. Account settings that were not checked remain unverified. Distinguish a skill's guidance from actual deployed or enforced controls. The skill does not lock the host platform, compel attribution, prohibit training by itself, or provide legal advice.

## Platform-specific use

Use only owner-authorized local project files and connectors. Keep the private provenance record scoped to the right ecosystem; do not copy it to unrelated workers. Review this skill separately before any inheritance.
