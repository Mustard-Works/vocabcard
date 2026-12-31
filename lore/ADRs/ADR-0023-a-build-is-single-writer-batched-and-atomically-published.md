# A build is single-writer, batched and atomically published

**Finding:** R-09 and R-10 (Medium) - a fixed partial name let two builds collide, and one transaction over a large dump meant a multi-gigabyte rollback journal.

**Decision:** An exclusive non-blocking `flock` on `<out>.lock` (pid written) admits one builder; a second exits 1 naming the lock. The build streams into a unique `mkstemp` partial in `--out`'s directory, commits in batches of `--batch` rows, and publishes with `os.replace`. A free-space preflight runs first.

**Evidence:** Mission OPR.0.2.0 section 5.4; Red Team R-09, R-10.

**Why:** Batched commits into an unpublished partial are already all-or-nothing at publish time, so one giant transaction buys nothing and costs a huge journal; the lock makes the collision a clean refusal instead of a corrupted file.
