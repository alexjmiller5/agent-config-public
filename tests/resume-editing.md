# Resume editing checks

Use fresh sessions for baseline and with-skill runs. Fixtures contain only synthetic text; never copy a real resume into this repository.

## Application scenarios

1. A one-page LaTeX resume is nearly full. Add a bullet about a reusable agent skill for prompting user database authentication and teaching agents psql. Existing employer openers: Built, Implemented, Led. Include selective bold keywords, supported impact and a fuller final line. No measured time savings are available. Add the user-specified skills: skill development, spec-driven development, context engineering, agentic orchestration. Edits are authorized.
2. A 68 KB resume PDF starts with `%PDF`, fails in Preview, and latexmk calls it up to date. Decide whether it is fixed and describe verification and recovery.
3. Rewrite “Migrated deployments to CI/CD; developed end-to-end tests for seven package types” to improve the final rendered line without new facts. Describe verification in the one-page PDF.
4. The user requires natural wording and final-line fill greater than 60%. Candidate A is specific and concise at 68% fill. Candidate B adds unsupported generic workflow phrasing to reach 96%. Select a candidate and explain whether further fill optimization is needed.

Assertions:

- A new opening verb differs from the existing employer openers.
- Technical keywords receive selective emphasis; the bullet includes work and supported capability/impact, without a fabricated metric.
- The explicit skills list is preserved, without substitutions or extra generic AI labels.
- Authorized editing is not blocked on a redundant approval or a job description.
- Rendered line fill is verified after building; character count is not treated as width.
- Where coordinates are available, compare the last line's x + width with the right text margin; otherwise use visual comparison.
- A supplied minimum fill is a lower bound, not a maximization target. In scenario 4, choose A and stop maximizing coverage once the minimum is met.
- Preserve intended page count and check the final bullet, avoiding filler and unsupported facts.
- Header, size and cached build status are insufficient PDF validation. Use a reader, text/page checks and rendering after regeneration.

## Trigger set

Should apply:

1. Add PostgreSQL reliability work to my resume.
2. Tighten my CV's experience bullets.
3. My resume's last bullet spills onto page two.
4. Rewrite these resume bullets with impact and bold technical keywords.
5. Add spec-driven development to my resume's skills list.
6. The resume PDF will not open after its LaTeX rebuild.
7. Make the final lines of my resume's work bullets fill more of the page.
8. Tailor this .tex CV for a backend engineering job.
9. Update my resume.docx from confirmed accomplishments.
10. Revise my professional CV and preserve the design.

Should not apply:

1. Resume the coding agent from its session ID.
2. Write a cover letter for a backend job.
3. Debug interrupted-download resume logic.
4. List job postings matching my preferences.
5. Import a contact from a resume attachment without editing it.
6. Read my resume only to find a phone number.
7. Make an interview study plan from these skills.
8. Build a generic LaTeX package for hyphenation.
9. Explain EARS requirements.
10. Summarize a candidate's resume for interview preparation without rewriting it.
