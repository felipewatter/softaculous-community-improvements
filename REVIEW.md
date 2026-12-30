# Softaculous on Control Web Panel · 30 ideas reviewed

Reviewed 30 December 2026. This is an independent comparison of public documentation, release notes and indexed discussions. Some forum pages require login. A proposal means that the specific workflow was not confirmed in the material reviewed. Different editions or configurations may already cover more.

## Decisions

| # | Candidate | Decision | Evidence or narrower scope |
|---|---|---|---|
| 01 | Scheduled backups | Covered | [Automated Backups][auto] supports scheduling. |
| 02 | Rotation by copy count | Covered | [Retention controls][auto] already exist. |
| 03 | Remote copies | Covered | [Remote destinations][remote] are documented. |
| 04 | Generic S3-compatible targets | Covered | [5.9.3][s3] announced support. Specific R2 behavior remains unverified. |
| 05 | Limit concurrent backups | Covered | [Prior request][cron] and [staff guidance][limit] describe the background process limit. |
| 06 | One-click recovery | Covered | [Restore workflow][restore] exists. |
| 07 | Upgrade failure rollback | Covered | [Admin upgrades][upgrade] describe backup recovery on failure. Scope matters for other update paths. |
| 08 | Automatic WordPress core updates | Covered | [WordPress Manager][wp] has update policies. |
| 09 | Update active plugins and themes | Covered | [Installation settings][edit] offer both controls. |
| 10 | Stage changes and push to live | Covered | [Push to Live][stage] includes deployment controls. |
| 11 | Central installation inventory | Covered | [Admin search][list] includes user and script filters. |
| 12 | API for outdated applications | Covered | [Outdated installations API][api] documents privileged access. |
| 13 | Reconcile manually updated versions | Covered | [Show Real Version][real] addresses stale records. |
| 14 | Scan for unmanaged sites | Covered | [Bulk import][import] includes a scan. |
| 15 | Backup and upgrade emails | Covered | [Email preferences][email] already exist. |
| 16 | Local install and upgrade callbacks | Covered | [Hooks][hooks] cover lifecycle callbacks. |
| 17 | WordPress hardening checklist | Covered | [Security measures][secure] include reversible settings. |
| 18 | Staging deployment log | Prior thread | Follow [20404][deploy] for the request. A safety copy alone does not prove a deployment history. |
| 19 | Generic PHP detection complaint | Prior thread | [3424][detect] discusses detection. [6.4.6][fix] covers CWP compatibility. No new bug asserted. |
| 20 | Proxy and redirect hints | Merge → 24 | Distinguish redirected HTTP from an independent PHP observation. Never infer the origin runtime from a proxy response. |
| 21 | Provider-specific backup badges including R2 | Merge → 25 | Report object evidence per copy regardless of the [storage backend][s3]. |
| 22 | Automatic rollback after a site outage | Merge → 27 | Keep an operator decision after an apparent success. [Failure recovery][upgrade] is separate. |
| 23 | Webhook retries and deduplication | Merge → 30 | Model stable event IDs and replay first. Leave outbound delivery to a separate opt-in integration. |
| 24 | CWP PHP comparison | Propose | Compare panel target, HTTP and HTTPS by minor version. Mark unavailable and redirected paths explicitly. See [CWP][cwp] and [PHP filters][filters]. |
| 25 | Backup evidence by copy | Propose | Separate recorded, listed, integrity checked and restore tested, retaining explicit failures. See [restore][restore]. |
| 26 | Backup window preview | Propose | Before [scheduled runs][auto], show which copies fit time and disk budgets, with reasons for deferral. |
| 27 | Post-update availability | Propose | Compare health before and after a successful update. Flag a new failure separately from a pre-existing one. See [admin upgrades][upgrade]. |
| 28 | Per-installation resource trends | Propose | Compare successive backup durations and sizes with a local baseline, beyond [admin logs][logs]. |
| 29 | Combined update summary | Propose | Aggregate core, plugin and theme counts with explicit missing inventory, complementing [app versions][api] and [per-site updates][edit]. |
| 30 | Minimal monitoring export | Propose | Offer a read-only, versioned JSON event feed with stable IDs, replay handling and no account details. See [hooks][hooks] and [logs][logs]. |

**Result** — 17 covered, 2 routed to earlier discussions, 4 merged and 7 retained. The offline demonstration covers the seven retained ideas. Vendor-side work would be needed for panel UI, automatic data collection and event delivery.

[auto]: https://www.softaculous.com/docs/enduser/automated-backups/
[remote]: https://www.softaculous.com/docs/enduser/backup-on-remote-server/
[s3]: https://www.softaculous.com/board/index.php?tid=18889
[cron]: https://www.softaculous.com/board/index.php?tid=17516
[limit]: https://www.softaculous.com/board/index.php?tid=18143
[restore]: https://www.softaculous.com/docs/enduser/how-to-restore-a-backup/
[upgrade]: https://www.softaculous.com/docs/admin/admin-upgrade-installations/
[wp]: https://www.softaculous.com/docs/enduser/wordpress-manager/
[edit]: https://www.softaculous.com/docs/enduser/how-to-edit-an-installation/
[stage]: https://www.softaculous.com/docs/enduser/push-to-live/
[list]: https://www.softaculous.com/docs/admin/admin-panel-list-installations/
[api]: https://www.softaculous.com/blog/docs/api/list-of-outdated-installations-api/
[real]: https://www.softaculous.com/docs/admin/show-real-version/
[import]: https://www.softaculous.com/docs/enduser/bulk-import-manual-installations/
[email]: https://www.softaculous.com/docs/enduser/unsubscribe-email-notifications/
[hooks]: https://www.softaculous.com/docs/admin/hooks/
[secure]: https://www.softaculous.com/docs/enduser/wordpress-manager-security-measures/
[deploy]: https://www.softaculous.com/board/index.php?tid=20404
[detect]: https://www.softaculous.com/board/index.php?tid=3424
[fix]: https://www.softaculous.com/news/softaculous/softaculous-6-4-6-released-41260.html
[cwp]: https://www.softaculous.com/docs/admin/installing-softaculous-in-centos-web-panel/
[filters]: https://www.softaculous.com/blog/docs/developers/filters/
[logs]: https://www.softaculous.com/docs/admin/softaculous-logs-admin-panel/
