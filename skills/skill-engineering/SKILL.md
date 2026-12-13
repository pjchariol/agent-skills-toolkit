---
name: skill-engineering
description: Design or improve reusable Agent Skills. Use to define triggers, scope instructions, choose supporting files, and verify discovery, behavior, and portability.
---

# Skill Engineering

Identify the user requests a skill should handle, the outcome it should
produce, and nearby requests that require different behavior.

- Define a clear responsibility and a description that helps the assistant
  select it. Keep core decisions and safeguards in the entry file. Add
  references, examples, or scripts when a concrete task requires them.
- Audit inputs and permissions. Keep sensitive originals outside shared
  files and use synthetic examples. Explain what each optional resource
  contributes and when it is loaded or run.
- Check the current Agent Skills specification and target assistant's
  documentation. Distinguish validation of the files from verified
  discovery, installation, and behavior on each product.
- Use focused examples to assess selection and outcome separately. Test a
  boundary case when skills overlap. Record limitations and make changes
  motivated by observed results.
