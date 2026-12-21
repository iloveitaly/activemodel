# Changelog

## [0.26.1](https://github.com/iloveitaly/activemodel/compare/v0.26.0...v0.26.1) (2026-12-21)


### Bug Fixes

* bump sqlmodel to 0.0.51 ([#226](https://github.com/iloveitaly/activemodel/issues/226)) ([7fc5189](https://github.com/iloveitaly/activemodel/commit/7fc5189a6404cdd9f0659621b1634cbba6a8c9ba))

## [0.26.0](https://github.com/iloveitaly/activemodel/compare/v0.25.3...v0.26.0) (2026-12-04)


### Features

* **typing:** add type annotations and ty regression checks ([5cf9483](https://github.com/iloveitaly/activemodel/commit/5cf948328d4048d337ae7ed85a1f6627118f9dc6))

## [0.25.3](https://github.com/iloveitaly/activemodel/compare/v0.25.2...v0.25.3) (2026-12-04)


### Bug Fixes

* bump sqlmodel from 0.0.49 to 0.0.50 ([#205](https://github.com/iloveitaly/activemodel/issues/205)) ([2cbc6d4](https://github.com/iloveitaly/activemodel/commit/2cbc6d458a115eebb3563d7d4973dbb8485f99ce))


### Documentation

* add note on auto-generating constraint names ([7625e97](https://github.com/iloveitaly/activemodel/commit/7625e9735e0b6f65ddc28203b981a238576cd35f))

## [0.25.2](https://github.com/iloveitaly/activemodel/compare/v0.25.1...v0.25.2) (2026-11-22)


### Documentation

* Update README.md ([ebe5126](https://github.com/iloveitaly/activemodel/commit/ebe5126a014d931c6cc3d2716bb5ee42a5673516))

## [0.25.1](https://github.com/iloveitaly/activemodel/compare/v0.25.0...v0.25.1) (2026-11-09)


### Bug Fixes

* ship sqlmodel 0.0.48 and typeid-python 0.3.11 ([91b2754](https://github.com/iloveitaly/activemodel/commit/91b27543d15e7a70e1e11a728efa8c357ece55e6))

## [0.25.0](https://github.com/iloveitaly/activemodel/compare/v0.24.3...v0.25.0) (2026-09-25)


### Features

* add recipe to enforce squash merges on github ([448b3a7](https://github.com/iloveitaly/activemodel/commit/448b3a76483e937d1ab9a112ff370a168c26dd5c))


### Bug Fixes

* bump SQLModel to 0.0.46 ([#168](https://github.com/iloveitaly/activemodel/issues/168)) ([869a645](https://github.com/iloveitaly/activemodel/commit/869a6456544805c346a2f78e83068bc8092ce8cf))

## [0.24.3](https://github.com/iloveitaly/activemodel/compare/v0.24.2...v0.24.3) (2026-09-05)


### Bug Fixes

* bump sqlmodel to 0.0.42 ([1aa3bfa](https://github.com/iloveitaly/activemodel/commit/1aa3bfa61b778cbc23b71b3922751c88bfd6159d))


### Documentation

* add guidelines for package development and ActiveModel ([21be732](https://github.com/iloveitaly/activemodel/commit/21be732610caf61f2a004573009004495ecd0b23))

## [0.24.2](https://github.com/iloveitaly/activemodel/compare/v0.24.1...v0.24.2) (2026-08-23)


### Bug Fixes

* lists of Pydantic models now correctly serialize using mode=json on model_dump, fixing support for datetime fields on Pydantic models and other fields that json.dumps doesn't handle, but Pydantic does ([#107](https://github.com/iloveitaly/activemodel/issues/107)) ([0e9704c](https://github.com/iloveitaly/activemodel/commit/0e9704c0ae889c2a0e079c519806abcc6c56e3b0))


### Documentation

* Improve docs tech architecture (Sphinx toolchain) ([#136](https://github.com/iloveitaly/activemodel/issues/136)) ([e1a43ed](https://github.com/iloveitaly/activemodel/commit/e1a43eda4c54bfec6458978fd2f9ae9232b6e648))

## [0.24.1](https://github.com/iloveitaly/activemodel/compare/v0.24.0...v0.24.1) (2026-07-17)


### Bug Fixes

* bump sqlmodel to 0.0.39 ([#127](https://github.com/iloveitaly/activemodel/issues/127)) ([57000b5](https://github.com/iloveitaly/activemodel/commit/57000b5b6c0d29c3af65511dc423943f0f347f6f))


### Documentation

* add `BaseModel.sole` finder ([#122](https://github.com/iloveitaly/activemodel/issues/122)) ([590b521](https://github.com/iloveitaly/activemodel/commit/590b5219dc66af79a6b55ea7dbd3ca1fba2524d9))

## [0.24.0](https://github.com/iloveitaly/activemodel/compare/v0.23.0...v0.24.0) (2026-06-18)


### Features

* add property_field decorator to combine property and computed_field ([1344653](https://github.com/iloveitaly/activemodel/commit/1344653eb4dfe7678dd5f7234bd1efc9fa3769ea))


### Documentation

* document TypeID and UUID comparison in typeid.md ([145a3e5](https://github.com/iloveitaly/activemodel/commit/145a3e50fbd991c1565e5c2c216c69f4112aab37))
* move TypeID documentation to dedicated page ([3fbca5c](https://github.com/iloveitaly/activemodel/commit/3fbca5ccaee14e75348f5453790099d9074b7b05))
* update instructions regarding comment style and requirements ([5396e8d](https://github.com/iloveitaly/activemodel/commit/5396e8d6ac6f0664580dd7b08928048e19afac28))
* update TypeID documentation with usage patterns ([1822126](https://github.com/iloveitaly/activemodel/commit/18221267c1ca1ea2cfa98f6d24ea8b9b0e060e32))

## [0.23.0](https://github.com/iloveitaly/activemodel/compare/v0.22.0...v0.23.0) (2026-05-07)


### Features

* add Date and Time support for Whenever models and schemas ([4ceeefd](https://github.com/iloveitaly/activemodel/commit/4ceeefdca992923b8edcfa962e94ac13b47b12d1))
* **factory:** add whenever type providers to ActiveModelFactory ([957e118](https://github.com/iloveitaly/activemodel/commit/957e118a418200724205761f0a38378b03fff62e))
* support whenever.Date and whenever.Time in models ([76d0392](https://github.com/iloveitaly/activemodel/commit/76d03923a6d39dfec306478060231b31fb00c170))


### Bug Fixes

* **activemodel:** prevent attribute access on expired or deleted instances ([5fb9450](https://github.com/iloveitaly/activemodel/commit/5fb9450ae900a6e05e79c8c7f50a2360a32a89ce))
* migrate datetime fields to ZonedDateTime ([8411946](https://github.com/iloveitaly/activemodel/commit/8411946de1b30bd15f59c6a42a8d0dff31273950))
* use None as default for exclude parameter in is_database_empty ([dbe9b22](https://github.com/iloveitaly/activemodel/commit/dbe9b22cbc0710289b004fab341eb79c28ac8718))


### Documentation

* add example for JSONB array with server-side default ([e9c0d9f](https://github.com/iloveitaly/activemodel/commit/e9c0d9fc466d157355c07e49894aaa7c39706508))
* add whenever integration documentation ([9a7c0a2](https://github.com/iloveitaly/activemodel/commit/9a7c0a2c447f46bc3ef55bd6d0f11223772b9b17))
* update patch documentation to reflect removed registry logic ([d95fa34](https://github.com/iloveitaly/activemodel/commit/d95fa3454a44abef1a54f57925802113a5da67cf))
* update whenever documentation with new types and pydantic limitations ([bee0a09](https://github.com/iloveitaly/activemodel/commit/bee0a092d15f95745241e12f7a41ca31050fa189))

## [0.22.0](https://github.com/iloveitaly/activemodel/compare/v0.21.0...v0.22.0) (2026-05-05)


### Features

* **query:** add no_autoflush support to QueryWrapper ([19dde68](https://github.com/iloveitaly/activemodel/commit/19dde680bc34a3ee246c529b48c568199ac9aca8))

## [0.21.0](https://github.com/iloveitaly/activemodel/compare/v0.20.0...v0.21.0) (2026-04-30)


### Features

* add raw mode to TypeIDType for polymorphic references ([1cbef17](https://github.com/iloveitaly/activemodel/commit/1cbef17f637dde8317a7747d9c1631d989832482))
* add support for whenever datetime types and latest typeid ([#75](https://github.com/iloveitaly/activemodel/issues/75)) ([b327d1a](https://github.com/iloveitaly/activemodel/commit/b327d1a6cac14d8837aa587f7a476ebc8973a84a))
* inject session into factory_boy and add test coverage ([cfd44d0](https://github.com/iloveitaly/activemodel/commit/cfd44d00c0a7aa9f83525c2f9fd6ff48e6ecdf32))
* **types:** add json schema support for TypeID and update docs ([693da4e](https://github.com/iloveitaly/activemodel/commit/693da4ee1381c1bc14a38e64c4e7806088c0b8eb))


### Bug Fixes

* **whenever:** round to microseconds on Linux for instant round-trip test ([b327d1a](https://github.com/iloveitaly/activemodel/commit/b327d1a6cac14d8837aa587f7a476ebc8973a84a))
* **whenever:** simplify instant round-trip precision check ([b327d1a](https://github.com/iloveitaly/activemodel/commit/b327d1a6cac14d8837aa587f7a476ebc8973a84a))


### Documentation

* add pytest integration documentation ([f842d37](https://github.com/iloveitaly/activemodel/commit/f842d37b07260cbe94d83725b53c4f51c25feb1c))
* Remove Python Versions badge from README ([09c4271](https://github.com/iloveitaly/activemodel/commit/09c4271a7ea5f47103dc1df8553a223bde107258))
* Update docs top navigation ([#81](https://github.com/iloveitaly/activemodel/issues/81)) ([19dd084](https://github.com/iloveitaly/activemodel/commit/19dd084a835e6588275f88a5760d9fd8c07a2062))
* update examples to use TypeIDPrimaryKey instead of TypeIDMixin ([0f39d81](https://github.com/iloveitaly/activemodel/commit/0f39d817d1df0eb0ed4a0156ff5e8348186f058f))
* **whenever:** clarify macOS vs Linux precision in instant test comment ([b327d1a](https://github.com/iloveitaly/activemodel/commit/b327d1a6cac14d8837aa587f7a476ebc8973a84a))

## [0.20.0](https://github.com/iloveitaly/activemodel/compare/v0.19.0...v0.20.0) (2026-04-10)


### Features

* **activemodel:** add automatic mutation tracking for JSONB fields ([d1e77fd](https://github.com/iloveitaly/activemodel/commit/d1e77fdd683ada630d501d096d1632eca10a9486))
* **activemodel:** add snapshot tracking for raw JSON containers ([eaebf8b](https://github.com/iloveitaly/activemodel/commit/eaebf8b3bbbd77cd27b8c80045b2de7a5bb4fc75))
* **activemodel:** expand jsonb tracking to support primitive lists ([cc4ff33](https://github.com/iloveitaly/activemodel/commit/cc4ff33ad2227419612ca509dc1183c30ae50828))
* add engine_options support to SessionManager ([a8381be](https://github.com/iloveitaly/activemodel/commit/a8381be0832eb508c47e7e6a1142dd49eeb3787b))
* **pydantic_json:** add warning for unsupported JSON field types ([89b4464](https://github.com/iloveitaly/activemodel/commit/89b4464a07cc942ca0447057e9d9cac31313e5a2))
* remove ACTIVEMODEL_LOG_SQL env var in favor of engine_options ([65ac88b](https://github.com/iloveitaly/activemodel/commit/65ac88b702f6fa6ef3379d9fbfa1fff97a193fa7))


### Bug Fixes

* **activemodel:** use getattr for field_info attributes to prevent access errors ([d65283e](https://github.com/iloveitaly/activemodel/commit/d65283e421078f45139328541d3343ea02485dba))


### Documentation

* add documentation for automatic JSONB mutation tracking ([b9e7790](https://github.com/iloveitaly/activemodel/commit/b9e77908319f1317cecb160044ee3e1770ba8d76))
* add examples page and link in navigation ([#70](https://github.com/iloveitaly/activemodel/issues/70)) ([6228270](https://github.com/iloveitaly/activemodel/commit/6228270b6f35419a46ac4c48fc883a0268236b03))
* document PydanticJSONMixin functionality and usage ([3fe7045](https://github.com/iloveitaly/activemodel/commit/3fe7045972b1806e447350addc3441e2d15eef2e))
* update mutation tracking documentation to reflect primitive list support ([e1d2e5f](https://github.com/iloveitaly/activemodel/commit/e1d2e5f274c9b3cd2acdebbb47938238c193e9a1))

## [0.19.0](https://github.com/iloveitaly/activemodel/compare/v0.18.0...v0.19.0) (2026-04-01)


### Features

* **activemodel:** add debug log for unsupported pydantic rehydration ([7a4fbf2](https://github.com/iloveitaly/activemodel/commit/7a4fbf221236bd8060fc90547c450947e64fb39a))
* add is_database_empty utility to detect unseeded state ([49c0336](https://github.com/iloveitaly/activemodel/commit/49c03364208120c11bf0761d0efa53bee254d62c))
* after_find and after_initialize ([#66](https://github.com/iloveitaly/activemodel/issues/66)) ([607c2c1](https://github.com/iloveitaly/activemodel/commit/607c2c1b6fc1925bc8028978ac29d601c42afb90))
* **mixins:** export PydanticJSONMixin in package init ([894955c](https://github.com/iloveitaly/activemodel/commit/894955cb720526c7db3cb54cadc3e70feec2edda))
* **model:** implement soft delete logic in SoftDeletionMixin ([fac58eb](https://github.com/iloveitaly/activemodel/commit/fac58ebf0829124de65d365d46745a794f43741c))


### Documentation

* add documentation for coding and command standards ([1779152](https://github.com/iloveitaly/activemodel/commit/177915269e8a442d1f87ee8f5ae8a14f628e0e45))
* add guide for alembic integration ([362f2c0](https://github.com/iloveitaly/activemodel/commit/362f2c0f8eee1bd065d4597e09f882c93c5cfe5b))
* include cli modules in documentation API reference ([67c9722](https://github.com/iloveitaly/activemodel/commit/67c97226580cb28b1606ba3bfb2a090c6194f515))
* update instruction on how to regenerate type stubs ([4de339f](https://github.com/iloveitaly/activemodel/commit/4de339fafc048716a5d8b782ca893376543cc604))
* update README with detailed feature list ([e800e0c](https://github.com/iloveitaly/activemodel/commit/e800e0c074bf7871eed25e4c0acae50791496ced))

## [0.18.0](https://github.com/iloveitaly/activemodel/compare/v0.17.0...v0.18.0) (2026-03-13)


### Features

* **docs:** add Sphinx documentation and deploy workflow ([#56](https://github.com/iloveitaly/activemodel/issues/56)) ([596de09](https://github.com/iloveitaly/activemodel/commit/596de099cfd1e5489904c8b49431d7f883590b9a))


### Bug Fixes

* deprecation warnings ([#52](https://github.com/iloveitaly/activemodel/issues/52)) ([7291f18](https://github.com/iloveitaly/activemodel/commit/7291f186f42758eccf73478782ce758c66fa64ac))
* include post_save in the same fixture session ([#54](https://github.com/iloveitaly/activemodel/issues/54)) ([c92c675](https://github.com/iloveitaly/activemodel/commit/c92c6755f03b6d9203b13dbdafd3f3bdca992162))

## [0.17.0](https://github.com/iloveitaly/activemodel/compare/v0.16.0...v0.17.0) (2026-03-13)


### Features

* sqlmodel upgrade, add last ([#50](https://github.com/iloveitaly/activemodel/issues/50)) ([2cd3487](https://github.com/iloveitaly/activemodel/commit/2cd3487fb657bd1b724fef403c2d77a7cbed1209))

## [0.15.1](https://github.com/iloveitaly/activemodel/compare/v0.15.0...v0.15.1) (2026-02-16)


### Bug Fixes

* upstream template upgrade ([#35](https://github.com/iloveitaly/activemodel/issues/35)) ([1dc0b13](https://github.com/iloveitaly/activemodel/commit/1dc0b133929cee64ccdb1156999789d29bbdd82e))

## [0.15.0](https://github.com/iloveitaly/activemodel/compare/v0.14.1...v0.15.0) (2026-02-04)


### Features

* sqlmodel 0.0.32 support ([#33](https://github.com/iloveitaly/activemodel/issues/33)) ([e2a104a](https://github.com/iloveitaly/activemodel/commit/e2a104a11cd1f530e52aa0d6b2e951752ef2bb92))

## [0.14.1](https://github.com/iloveitaly/activemodel/compare/v0.14.0...v0.14.1) (2026-01-14)


### Bug Fixes

* work with latest sqlmodel which drops v1 ([79920c6](https://github.com/iloveitaly/activemodel/commit/79920c63913b0a1d6824efc84719e6ea41b483eb))


### Documentation

* add pydantic v2 compatibility notes to typeid_patch.py ([7d3f43a](https://github.com/iloveitaly/activemodel/commit/7d3f43a0b1a3c2c51d46ef0530aabee7392f75ec))
* add warning log for missing session in ActiveModelFactory ([317dd22](https://github.com/iloveitaly/activemodel/commit/317dd22b4abe5d9261d8c7f69a7b32b9c7b2d4de))

## [0.14.0](https://github.com/iloveitaly/activemodel/compare/v0.13.0...v0.14.0) (2025-10-16)


### Features

* **query_wrapper:** add efficient exists() query method with tests ([257452f](https://github.com/iloveitaly/activemodel/commit/257452fdf976ce263b13997816a3b1b81d2902e9))
* **query:** add sample() to query wrapper for random row selection ([d35800c](https://github.com/iloveitaly/activemodel/commit/d35800c46244db21fd92e615609b895acdee25dc))


### Bug Fixes

* handle tuples and Optionals in JSON mixin ([1aa1018](https://github.com/iloveitaly/activemodel/commit/1aa1018d9714a43089fa9943daf1b4fcbc7742b9))


### Documentation

* clarify global_session usage in complex test scenarios ([a131b0f](https://github.com/iloveitaly/activemodel/commit/a131b0f64287b4225ac1eb2289e6ce6f006aa4d5))
* fastapi-sqla ([2183686](https://github.com/iloveitaly/activemodel/commit/2183686421095856c59649c51c03ba1edaea9515))

## [0.13.0](https://github.com/iloveitaly/activemodel/compare/v0.12.0...v0.13.0) (2025-09-05)


### Features

* rewritten lifecycle hooks that actually work ([af4e6fe](https://github.com/iloveitaly/activemodel/commit/af4e6fe75099ef1cc6a998b471f48f32ee8b7d5d))

## [0.12.0](https://github.com/iloveitaly/activemodel/compare/v0.11.0...v0.12.0) (2025-09-03)


### Features

* add ActiveModelFactory helpers for session management and typeid generation ([a6b9915](https://github.com/iloveitaly/activemodel/commit/a6b9915cc0c74c3b0d1421bc3d0300c1a2f63426))
* add base SQLModel and ActiveModel polyfactory factories ([12a5e1d](https://github.com/iloveitaly/activemodel/commit/12a5e1db9be741f12db174d5a25f6c2eee61a446))
* add one_or_none method to BaseModel for safe queries ([7574777](https://github.com/iloveitaly/activemodel/commit/75747773f99a7a6cc82d2ca784ce607abd7ae511))
* add pytest db_session fixture ([22d2ad8](https://github.com/iloveitaly/activemodel/commit/22d2ad8cbd77260c1c73524f3251ef7fd145caec))
* add scalar method to QueryWrapper and return from delete ([3d68097](https://github.com/iloveitaly/activemodel/commit/3d680972b6a60b43de6d3826d4289b0f81847b74))
* add SQLAlchemy protocol generation script ([6e4524e](https://github.com/iloveitaly/activemodel/commit/6e4524ed73644bea5b837ce2a9a7a1994b19df00))
* add test_session context manager for test DB interactions ([d7a8112](https://github.com/iloveitaly/activemodel/commit/d7a8112f6b303a50df62ca55a0ca8a9c864e4686))
* export test_session from activemodel.pytest ([9bf692a](https://github.com/iloveitaly/activemodel/commit/9bf692a72937d9a87a1ba2e574cff6dc4000bafd))
* **pytest:** omit truncation tables, truncation db fixture ([f20f17e](https://github.com/iloveitaly/activemodel/commit/f20f17ea0854dfbde09e86f9446d57d33ab516e8))
* support engine options ([9b00ecd](https://github.com/iloveitaly/activemodel/commit/9b00ecd4a7b1ac95a6a16b1e7727ef37afe81e00))
* support passing session to global_session context manager ([567708a](https://github.com/iloveitaly/activemodel/commit/567708aeb6642e75b21932d599cd1431f62c4c65))


### Bug Fixes

* add return type to ActiveModelFactory save method ([96f4a0a](https://github.com/iloveitaly/activemodel/commit/96f4a0a70eb72b14dea8df16b9e92a4b79122285))
* add ruff link + check on autogenerated types ([91ae5ea](https://github.com/iloveitaly/activemodel/commit/91ae5ea079533dc7e5600cf99c757ec5c6cd872f))
* allow reentrant global_session when using same session reference ([d4d7949](https://github.com/iloveitaly/activemodel/commit/d4d79493afdf7ef6ae36f9f6d1c2949eb2b7c393))
* clarify duplicate TypeID prefix error message ([a73c221](https://github.com/iloveitaly/activemodel/commit/a73c221fd51c1efa70812eb1a21a96f0af7faadc))
* prevent factories from setting timestamp fields by default ([5d78745](https://github.com/iloveitaly/activemodel/commit/5d7874506047b7ae91f22566e1dc2c64d68814f4))


### Documentation

* added related issue ([3c47e60](https://github.com/iloveitaly/activemodel/commit/3c47e601b8f3eb8a85d9cb84a3e64df68ea10d90))
* clarify session management and querying in usage section ([cdadaff](https://github.com/iloveitaly/activemodel/commit/cdadafffa1ac835f2f6419f40de5bf2f281f94d2))
* connection pool tip ([5d92b99](https://github.com/iloveitaly/activemodel/commit/5d92b992d4f71af0bf8244826cd4d12281fe350b))
* fix JSONB usage in example and clarify imports in README ([386e69d](https://github.com/iloveitaly/activemodel/commit/386e69d5ad99baddfba119f62b6d3c6a53809857))
* improve base model tablename docstring ([de98cbc](https://github.com/iloveitaly/activemodel/commit/de98cbcff0b2ef903207f4c65fb1aa6e014cf40c))
* **pytest:** clarify ActiveModelFactory.save behavior with relationships and truncation ([6ee2cbe](https://github.com/iloveitaly/activemodel/commit/6ee2cbef23601943271a36a90f2f453de4519c72))
* **typeid:** clarify exception on invalid UUID string ([bf13a7e](https://github.com/iloveitaly/activemodel/commit/bf13a7e7e537d41a94ff926dcabf316b0d62625b))
* update TODOs for testing, constraints, and unique key suggestions ([6010f8f](https://github.com/iloveitaly/activemodel/commit/6010f8fec1c3bdb22d68ac3b545ebeafd6bd04ef))

## [0.11.0](https://github.com/iloveitaly/activemodel/compare/v0.10.0...v0.11.0) (2025-04-05)


### Features

* add pydantic patch for TypeID schema serialization ([767726e](https://github.com/iloveitaly/activemodel/commit/767726eaf2a20f1c65162ba7d3a599495c83f721))
* add typeid prefix to db field comments ([34e4574](https://github.com/iloveitaly/activemodel/commit/34e457488a6e59c4e7daf1d7495b59ac64bd7ea2))
* render TypeIDType in plain old pydantic models ([8aa0a4d](https://github.com/iloveitaly/activemodel/commit/8aa0a4db51b425a60889064e723129041e418da5))


### Bug Fixes

* typing on upsert properly returns self ([8965113](https://github.com/iloveitaly/activemodel/commit/896511399c818e8a4a1c01ed324921e04073a279))


### Documentation

* add advanced SQLAlchemy tips to README.md ([c624ac0](https://github.com/iloveitaly/activemodel/commit/c624ac0712598d06759166ce9f91a37f40fefcfe))
* update comments in session_manager to clarify usage ([e657a2e](https://github.com/iloveitaly/activemodel/commit/e657a2e5985be6f0770bf945fc062a05dcff8cc8))

## [0.10.0](https://github.com/iloveitaly/activemodel/compare/v0.9.0...v0.10.0) (2025-04-01)


### Features

* add upsert method for PostgreSQL support in BaseModel ([d639de6](https://github.com/iloveitaly/activemodel/commit/d639de6cb498b72cd4b42422822c7d59ca6a646c))
* prevent nested global sessions and add test ([3aca2cc](https://github.com/iloveitaly/activemodel/commit/3aca2ccadf3e029801d5e517f5e660af44564f73))
* return upserted model and enhance upsert tests ([df2359a](https://github.com/iloveitaly/activemodel/commit/df2359a4ba8a00305bd3d5024b9789642b7b4718))


### Bug Fixes

* use sa_column default instead of sqlmodel ([37e299d](https://github.com/iloveitaly/activemodel/commit/37e299d43dcec7db2cdfd3bc3b572b31b3234f35))


### Documentation

* enhance docstrings in BaseModel for clarity ([12a5dee](https://github.com/iloveitaly/activemodel/commit/12a5deec1ee2480410bbad9250b253991dd12d86))

## [0.9.0](https://github.com/iloveitaly/activemodel/compare/v0.8.0...v0.9.0) (2025-03-26)


### Features

* add flag_modified and modified_fields to BaseModel ([3059903](https://github.com/iloveitaly/activemodel/commit/305990387797f4fde26c7c89a8d332b6ef7ff21f))
* add refresh method to BaseModel for database sync ([59be3bb](https://github.com/iloveitaly/activemodel/commit/59be3bb87c64c865b08a2856f043678650c07194))
* add robust record retrieval methods to BaseModel ([d15b5a1](https://github.com/iloveitaly/activemodel/commit/d15b5a1ffbbb18b6fde94d64dbc76f45c21f7da8))


### Bug Fixes

* use set_committed_value in PydanticJSONMixin ([5446204](https://github.com/iloveitaly/activemodel/commit/5446204fc4b17ed5f1daa4c898f5ba2242b0fc40))


### Documentation

* update TODOs and correct typeid return value ([52b2514](https://github.com/iloveitaly/activemodel/commit/52b2514b6d30212a56e34c2fe4c849ff79e36e6a))

## [0.8.0](https://github.com/iloveitaly/activemodel/compare/v0.7.0...v0.8.0) (2025-03-18)


### Features

* add BaseModel.where method and update test cases ([9fe4c5a](https://github.com/iloveitaly/activemodel/commit/9fe4c5af619690ffb6344cf5c74a2d4b2b46ef02))
* add primary_key_field ([947a410](https://github.com/iloveitaly/activemodel/commit/947a410766dd764e8ac5b3177152d2ff22cdb609))
* log start of database transaction in tests ([ac90d6f](https://github.com/iloveitaly/activemodel/commit/ac90d6f18bb0a4cca68527dec9c55b4af1f6e851))
* reload json fields when record is reloaded from db ([c013082](https://github.com/iloveitaly/activemodel/commit/c013082004bb3a93e81f00eb0c990833a9cae7e2))


### Bug Fixes

* yield session object in global_session function ([47b33cc](https://github.com/iloveitaly/activemodel/commit/47b33cc1aa66d6076363635191c297c52fcc3deb))


### Documentation

* add comments to clarify SessionManager use and config ([e73561b](https://github.com/iloveitaly/activemodel/commit/e73561b3d52e617a0f92da5cd93981ff429da16f))
* update comments and README with additional examples and info ([209ee36](https://github.com/iloveitaly/activemodel/commit/209ee36a9df53f927cd9e5b2bb15b3a5776b34ce))
* update README with setup instructions and SQLModel tips ([f2520b5](https://github.com/iloveitaly/activemodel/commit/f2520b5fa5d7c462e8f7a591b83d874239a34b8d))

## [0.7.0](https://github.com/iloveitaly/activemodel/compare/v0.6.0...v0.7.0) (2025-02-08)


### Features

* **migrations:** add test to validate autogenerated migrations ([03e0511](https://github.com/iloveitaly/activemodel/commit/03e0511b90307091448f165cca1976ca37e41d4a))


### Bug Fixes

* filter migration files to include only Python files in test ([76f6723](https://github.com/iloveitaly/activemodel/commit/76f672349f24c34284c190368e71a5d4116c3293))
* make another_with_index optional in ExampleRecord ([2ace729](https://github.com/iloveitaly/activemodel/commit/2ace7292bcc84907818f8719571a2bfcafecfd6b))


### Documentation

* enhance README with alembic integration instructions ([a7ac734](https://github.com/iloveitaly/activemodel/commit/a7ac734c5f456afb605ce4e7d0e5111835bfb5f6))
* improve Alembic integration guidance and resources ([1206278](https://github.com/iloveitaly/activemodel/commit/1206278ae292669bff5a1eb4747d81225dd420e9))

## [0.6.0](https://github.com/iloveitaly/activemodel/compare/v0.5.0...v0.6.0) (2025-02-08)


### Features

* add active model meta functionality with comments ([4180df7](https://github.com/iloveitaly/activemodel/commit/4180df73c8e49fb2da970f934856ac89cd9f4ebc))
* add Celery encoder for TypeID serialization ([416b04a](https://github.com/iloveitaly/activemodel/commit/416b04ad4bff5f156886fe5519c24505e380f9c7))
* add data initialization on model load ([00a90ce](https://github.com/iloveitaly/activemodel/commit/00a90cef17d4d5ef1530df21357812d974488012))
* add field comments to SQLModel metadata ([c32bb9a](https://github.com/iloveitaly/activemodel/commit/c32bb9a45be0e0dd90bc967d28141bf460b524d3))
* add initial TypeIDType import to __init__.py ([8594dff](https://github.com/iloveitaly/activemodel/commit/8594dffd5ac7fb03ae07bdd8c81e556e1542176e))
* add JSON serialization for Pydantic models ([1213f2f](https://github.com/iloveitaly/activemodel/commit/1213f2f2bcee0a006eb58658565484ebb60727d5))
* add playground script for interactive database testing ([fbe419a](https://github.com/iloveitaly/activemodel/commit/fbe419aa6d0edde5abbcdf405f7b037317730df1))
* add soft deletion mixin for model handling ([2e24e26](https://github.com/iloveitaly/activemodel/commit/2e24e26e0283189d18a7b51b068bd63d58b5e3dd))
* add TypeID validation and refactor TypeIDType ([5a2a49e](https://github.com/iloveitaly/activemodel/commit/5a2a49e1ee10cb648b4fedc7fd3e262ba5d8e0f1))
* add utility to import all SQLModel subclasses ([e850016](https://github.com/iloveitaly/activemodel/commit/e85001632524130eac461e6cff23691fcb1c6bbb))
* enforce unique non-empty prefixes in TypeIDMixin ([a167293](https://github.com/iloveitaly/activemodel/commit/a167293996b319759c8b01c49a05ab0f8dd1d153))
* enhance foreign key handling and add validation ([61d5849](https://github.com/iloveitaly/activemodel/commit/61d58495a64c7d87d4c5ad1f1cfe0dd4649fe523))
* enhance query handling and testing in ORM ([363c0dd](https://github.com/iloveitaly/activemodel/commit/363c0dd67b24ba4e860799555e25d51a3c8d4b0d))
* enhance schema handling with new json schema generation ([3ba47b6](https://github.com/iloveitaly/activemodel/commit/3ba47b6c150d80e24691c8eba195b800cc3ba61c))
* enhance session management and JSON serialization ([c74804b](https://github.com/iloveitaly/activemodel/commit/c74804b005e7667b5b18cb4f9b03f52cdcb72313))
* handle dict annotations in PydanticJSONMixin ([085c6a9](https://github.com/iloveitaly/activemodel/commit/085c6a96d02e0d1521c6c58be38cf5b7d3a667af))
* integrate field description as SQL comment ([cd98fe4](https://github.com/iloveitaly/activemodel/commit/cd98fe4b3024d55dbd9e7951d65b3b73b2aa3cf8))
* integrate table comment extraction for models ([b7b9722](https://github.com/iloveitaly/activemodel/commit/b7b97224244b886f2067c0f5a0aea3c77c6bbe82))
* integrate TypeID with Pydantic schema handling ([ab7ded9](https://github.com/iloveitaly/activemodel/commit/ab7ded9e472abdab8e34205e15fc643db842904d))
* patch FieldInfo for comment support ([e85d154](https://github.com/iloveitaly/activemodel/commit/e85d1543856be8bd19f185e025a43f20aa9a01cb))
* **test:** enhance ORM tests and introduce QueryWrapper test ([be98abb](https://github.com/iloveitaly/activemodel/commit/be98abb1bb5abe34cf42ebba7b63b89a942e487e))


### Bug Fixes

* attempt at using a context manager, no joy ([409ed6d](https://github.com/iloveitaly/activemodel/commit/409ed6de7618c0fcce7fa8fde2f77e0c612c39cb))
* return True upon successful delete operation ([444a5f5](https://github.com/iloveitaly/activemodel/commit/444a5f561a04fb2dad549c4ffc5a05cc31453fca))
* support lots of UUID inputs ([783a9fe](https://github.com/iloveitaly/activemodel/commit/783a9fe7f733b346cd6bf2401a9ae134ec785cf6))


### Documentation

* add example queries to the README file ([f3e878c](https://github.com/iloveitaly/activemodel/commit/f3e878cb72e62fdec727f7b268806d850ea145f0))
* add new controller project ([c10bc29](https://github.com/iloveitaly/activemodel/commit/c10bc2946b8819812810271c195e317c19269adc))
* add usage example for Appointment model in README ([7d9ac70](https://github.com/iloveitaly/activemodel/commit/7d9ac708b6bc5c77d3dde0a904ddb6c24c7f2710))
* expand README with setup and usage sections ([c471f5f](https://github.com/iloveitaly/activemodel/commit/c471f5ff6359e2ab06e9e9053b416dc4f19dd26a))
* update README with TypeID integration details ([6112888](https://github.com/iloveitaly/activemodel/commit/6112888a4ac0fc8601bf57daba638db6b5bc6788))

## [0.5.0](https://github.com/iloveitaly/activemodel/compare/v0.4.0...v0.5.0) (2024-11-28)


### Features

* add methods for finding or creating records in model ([f1fd2f2](https://github.com/iloveitaly/activemodel/commit/f1fd2f2d65f182631b5df6a1ab20bf2f9a269607))



## [0.4.0](https://github.com/iloveitaly/activemodel/compare/v0.3.0...v0.4.0) (2024-11-26)


### Bug Fixes

* update uv version to 0.5.4 ([1d77c39](https://github.com/iloveitaly/activemodel/commit/1d77c39e2234b98335e7206626dc2fdca0b34b79))


### Features

* add database truncation functionality for tests ([177abf9](https://github.com/iloveitaly/activemodel/commit/177abf91c8b25295cb93878433132302f8caffbc))
* add FastAPISessionMaker for SQLAlchemy session management ([b80f045](https://github.com/iloveitaly/activemodel/commit/b80f045e52c908c7b1ae8721e42ee2796c8e85bc))
* add mixins for timestamps and TypeID handling ([51a6128](https://github.com/iloveitaly/activemodel/commit/51a6128e6d0f45e5801821b99e399ae0bcfca624))
* add python-decouple-typed as a dependency ([d495ad4](https://github.com/iloveitaly/activemodel/commit/d495ad419494c0c387a331a9d0ef4d112df83af7))
* add typeid-python dependency to project requirements ([998762f](https://github.com/iloveitaly/activemodel/commit/998762fda8f62a078fc3a4afa8c09f5af323dcfb))
* implement database reset methods for tests ([9cec29d](https://github.com/iloveitaly/activemodel/commit/9cec29d2ad89a871d4cbda2a6b8ad3a1ef50df6e))
* lots of stuff :) ([0510d20](https://github.com/iloveitaly/activemodel/commit/0510d20a807829db4f6b454ee2915c32ecedb323))



## [0.3.0](https://github.com/iloveitaly/activemodel/compare/v0.2.0...v0.3.0) (2024-11-20)


### Features

* add inspiration section to README and update TODO ([b11fb09](https://github.com/iloveitaly/activemodel/commit/b11fb09eb95e338de7358ba070fac0e75eda9909))



## [0.2.0](https://github.com/iloveitaly/activemodel/compare/193f839c9ace154e7aaa0a9770400031d0e67cd3...v0.2.0) (2024-11-16)


### Bug Fixes

* update uv version and rename test file location ([9389fd2](https://github.com/iloveitaly/activemodel/commit/9389fd2e20e75ea322cd55bb699777978a9d282d))


### Features

* add Redis and Postgres services to CI workflow ([b9cb0ba](https://github.com/iloveitaly/activemodel/commit/b9cb0baca6bd46092437552ddf1d317a528983ca))
* automate tablename generation from camelCase ([193f839](https://github.com/iloveitaly/activemodel/commit/193f839c9ace154e7aaa0a9770400031d0e67cd3))
* enhance project description and keywords in config ([10c5707](https://github.com/iloveitaly/activemodel/commit/10c570786925fa9d7a397cb6f503b658df00aa4f))
