# Juniper Linux website — prototype

A deliberately vintage, accessible, framework-free static website. Inspired by early community Linux websites and the navigation density of FreeWear, but no FreeWear assets or source copied. Public project information checked against the public Juniper Linux main README, roadmap, and development documentation on 2026-12-29. No installable ISO or production release is claimed.

## Preview

From the repository root run `python3 -m http.server 8000 --directory public`. Open http://localhost:8000. Requires no build tools, JavaScript or remote assets.

## Deployment handoff

Cloudflare Pages Free, Git-connected to the separate website repository only. Framework preset: None; production branch: main; build command: exit 0; build output directory: public. Project name `juniper` if available. Confirm preview and production deployment, HTTPS, mobile layout and all links; no billing or paid domain. No broad GitHub access. If the hostname is taken, ask Josef before choosing another. Preserve owner control of main; no production deployment unless the approved website source is ready.

## Licensing

The existing unmodified ASCII logo comes from https://github.com/kebbskykebab-design/juniper-linux/blob/main/rootfs/usr/share/juniper/logo.txt and is credited to Juniper Linux, CC BY 4.0. Favicon is an original stylized illustration, pending owner acceptance of the site prototype. Proposed Juniper website original source GPL-3.0-or-later; documentation and artwork CC BY 4.0, to the extent licensable. No trademark license. Preserve upstream notices.


## Blog

The Blog menu links to the dated static development log in public/index.html. Each article has a stable date-based anchor. New entries should be added at the top, fact-checked against public project evidence, and reviewed before deployment. Do not publish private QA details or claim an unapproved release. No CMS, database, tracker or JavaScript is needed.
