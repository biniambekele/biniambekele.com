# biniambekele.com

[![Test](https://github.com/biniambekele/biniambekele.com/actions/workflows/test.yml/badge.svg?branch=main&event=push)](https://github.com/biniambekele/biniambekele.com/actions/workflows/test.yml)

[biniambekele.com website](https://biniambekele.com)

## Getting Started

1. Install the Node.js version specified in `.nvmrc`.
1. Run `npm ci` to install the locked dependencies.
1. Run `npm run server`, which serves `public/`
1. Navigate to `http://localhost:8080` in a web browser

## Verification

Run `make check` with Docker available to lint the site checker, check formatting with Prettier and verify the site's local assets in `public/`.

## Production

Only `public/` is served. Everything else in the repository, such as `resources/` and the npm files, stays off the web.

Ansible
[variables](https://docs.ansible.com/ansible/latest/user_guide/playbooks_variables.html) definition for use with
[ansible-workstation](https://github.com/andornaut/ansible-workstation) and
[ansible-role-nginx](https://github.com/andornaut/ansible-role-nginx):

```yaml
websites:
  - domain: biniambekele.com
    repo: https://github.com/biniambekele/biniambekele.com.git
    path: public
```
