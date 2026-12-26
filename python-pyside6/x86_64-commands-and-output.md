# python-pyside6 6.12.0 · x86_64

[Package](README.md) · [Scripts and logs](appendix.md) · [OBS](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/python-pyside6)

Test Qt bindings, Shiboken type handling and the existing Python-to-C++ converter.

Test environment · openRuyi Creek container on a Fedora 44 VMware VM. OBS RPMs with openRuyi Base dependencies.

| Tests | Build | Install | Conditional files | Smoke | Installed tests |
|---|---|---|---|---|---|
| [OFF](#x86_64-off) | [OBS pass (archived)](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/python-pyside6/appendix.md) | PASS | absent | PASS | 1 entry (1 failed) · 1 case (1 failed) |
| [ON](#x86_64-on) | [OBS pass (archived)](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/python-pyside6/appendix.md) | PASS | present | PASS | 38 entries (37 passed, 1 failed) · 320 cases (318 passed, 1 failed, 1 expected failure) |

The x86_64 results use the last successful OBS jobs. The later revision changes only RISC-V scheduling constraints and disables new x86_64 jobs.

The existing qtpy2cpp test uses ast.NameConstant, which Python 3.15 removed. It fails with the switch both off and on.

<a id="x86_64-off"></a>

## Tests OFF

Build-time checks · 100% tests passed out of 156.

These entries also ship with tests disabled.

[Build log](evidence/x86_64-off-build.log.gz) · [Run scripts and logs](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/python-pyside6/appendix.md)

### Installed tests · OFF

1 of 1 entry invoked. Case totals use individually reported results.

| Test item | Entry result | Cases | Case outcomes |
|---|---|---:|---|
| [<code>test_qtpy2cpp.py</code>](#off-1) | FAIL | 1 | 1 failed |

Cases share the command and process exit shown above them unless listed individually.


<details>
<summary>Environment variables per invocation</summary>

E1

```json
{
  "QT_QPA_PLATFORM": "offscreen"
}
```

</details>

<a id="off-1"></a>

### 1. test_qtpy2cpp.py

**FAIL** · exit 1 · 1 pytest results · 1 failed · E1 · UID 2000 · <code>entry-00000.log</code>

```sh
python3 -m pytest -vv -o cache_dir=/tmp/tester/pytest-cache /usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/test_qtpy2cpp.py
```

The converter still refers to ast.NameConstant on Python 3.15.


| Case | Result |
|---|---|
| <code>../../usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/test_qtpy2cpp.py::test_examples</code> | FAIL |


<details>
<summary>Installation, verification and smoke commands</summary>

**install** · exit 0

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/python-pyside6-6.12.0-4.1.nor.it20261201off.x86_64.rpm /bundle/rpms/python-shiboken6-6.12.0-4.1.nor.it20261201off.x86_64.rpm /bundle/rpms/shiboken6-6.12.0-4.1.nor.it20261201off.x86_64.rpm clang python-pytest diffutils
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' python-pyside6 python-shiboken6 shiboken6
```

**dependency-check** · exit 0

```sh
dnf check
```

**smoke-0** · exit 0

```sh
python3 -c 'from PySide6.QtCore import qVersion; print(qVersion())'
```

</details>

<a id="x86_64-on"></a>

## Tests ON

Build-time checks · 100% tests passed out of 156.

[Build log](evidence/x86_64-on-build.log.gz) · [Run scripts and logs](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/python-pyside6/appendix.md)

### Installed tests · ON

38 of 38 entries invoked. Case totals use individually reported results.

| Test item | Entry result | Cases | Case outcomes |
|---|---|---:|---|
| [<code>test_qtpy2cpp.py</code>](#on-1) | FAIL | 1 | 1 failed |
| [<code>testabstractmetaclass</code>](#on-2) | PASS | 31 | 31 passed |
| [<code>testabstractmetatype</code>](#on-3) | PASS | 15 | 15 passed |
| [<code>testaddfunction</code>](#on-4) | PASS | 21 | 21 passed |
| [<code>testarrayargument</code>](#on-5) | PASS | 6 | 6 passed |
| [<code>testclangparser</code>](#on-6) | PASS | 14 | 14 passed |
| [<code>testcodeinjection</code>](#on-7) | PASS | 8 | 8 passed |
| [<code>testcontainer</code>](#on-8) | PASS | 4 | 4 passed |
| [<code>testconversionoperator</code>](#on-9) | PASS | 7 | 7 passed |
| [<code>testconversionruletag</code>](#on-10) | PASS | 6 | 6 passed |
| [<code>testctorinformation</code>](#on-11) | PASS | 4 | 4 passed |
| [<code>testdroptypeentries</code>](#on-12) | PASS | 10 | 10 passed |
| [<code>testdtorinformation</code>](#on-13) | PASS | 7 | 7 passed |
| [<code>testenum</code>](#on-14) | PASS | 28 | 28 passed |
| [<code>testextrainclude</code>](#on-15) | PASS | 4 | 4 passed |
| [<code>testfunctiontag</code>](#on-16) | PASS | 5 | 5 passed |
| [<code>testimplicitconversions</code>](#on-17) | PASS | 6 | 6 passed |
| [<code>testinserttemplate</code>](#on-18) | PASS | 4 | 4 passed |
| [<code>testmodifydocumentation</code>](#on-19) | PASS | 4 | 4 passed |
| [<code>testmodifyfunction</code>](#on-20) | PASS | 19 | 19 passed |
| [<code>testmultipleinheritance</code>](#on-21) | PASS | 3 | 3 passed |
| [<code>testnamespace</code>](#on-22) | PASS | 4 | 4 passed |
| [<code>testnestedtypes</code>](#on-23) | PASS | 4 | 4 passed |
| [<code>testnumericaltypedef</code>](#on-24) | PASS | 4 | 4 passed |
| [<code>testprimitivetypetag</code>](#on-25) | PASS | 3 | 3 passed |
| [<code>testrefcounttag</code>](#on-26) | PASS | 4 | 4 passed |
| [<code>testreferencetopointer</code>](#on-27) | PASS | 3 | 3 passed |
| [<code>testremovefield</code>](#on-28) | PASS | 4 | 4 passed |
| [<code>testremoveimplconv</code>](#on-29) | PASS | 3 | 3 passed |
| [<code>testremoveoperatormethod</code>](#on-30) | PASS | 3 | 3 passed |
| [<code>testresolvetype</code>](#on-31) | PASS | 21 | 21 passed |
| [<code>testreverseoperators</code>](#on-32) | PASS | 5 | 5 passed |
| [<code>testtemplates</code>](#on-33) | PASS | 18 | 18 passed |
| [<code>testtoposort</code>](#on-34) | PASS | 5 | 5 passed |
| [<code>testtyperevision</code>](#on-35) | PASS | 7 | 7 passed |
| [<code>testvaluetypedefaultctortag</code>](#on-36) | PASS | 3 | 3 passed |
| [<code>testvoidarg</code>](#on-37) | PASS | 5 | 5 passed |
| [<code>qtxmltosphinxtest</code>](#on-38) | PASS | 17 | 16 passed, 1 expected failure |

Cases share the command and process exit shown above them unless listed individually.


<details>
<summary>Environment variables per invocation</summary>

E1

```json
{
  "QT_QPA_PLATFORM": "offscreen"
}
```

</details>

<a id="on-1"></a>

### 1. test_qtpy2cpp.py

**FAIL** · exit 1 · 1 pytest results · 1 failed · E1 · UID 2000 · <code>entry-00000.log</code>

```sh
python3 -m pytest -vv -o cache_dir=/tmp/tester/pytest-cache /usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/test_qtpy2cpp.py
```

The converter still refers to ast.NameConstant on Python 3.15.


| Case | Result |
|---|---|
| <code>../../usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/test_qtpy2cpp.py::test_examples</code> | FAIL |

<a id="on-2"></a>

### 2. testabstractmetaclass

**PASS** · exit 0 · 31 Qt Test results · 31 passed · E1 · UID 2000 · <code>entry-00001.log</code>

```sh
/usr/share/apiextractor/tests/testabstractmetaclass
```

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>TestAbstractMetaClass::initTestCase()</code> | PASS |
| <code>TestAbstractMetaClass::testClassName()</code> | PASS |
| <code>TestAbstractMetaClass::testClassNameUnderNamespace()</code> | PASS |
| <code>TestAbstractMetaClass::testVirtualMethods()</code> | PASS |
| <code>TestAbstractMetaClass::testVirtualBase()</code> | PASS |
| <code>TestAbstractMetaClass::testDefaultValues()</code> | PASS |
| <code>TestAbstractMetaClass::testModifiedDefaultValues()</code> | PASS |
| <code>TestAbstractMetaClass::testInnerClassOfAPolymorphicOne()</code> | PASS |
| <code>TestAbstractMetaClass::testForwardDeclaredInnerClass()</code> | PASS |
| <code>TestAbstractMetaClass::testSpecialFunctions()</code> | PASS |
| <code>TestAbstractMetaClass::testClassDefaultConstructors()</code> | PASS |
| <code>TestAbstractMetaClass::testClassInheritedDefaultConstructors()</code> | PASS |
| <code>TestAbstractMetaClass::testAbstractClassDefaultConstructors()</code> | PASS |
| <code>TestAbstractMetaClass::testObjectTypesMustNotHaveCopyConstructors()</code> | PASS |
| <code>TestAbstractMetaClass::testValueConstructors(implicit copy/default)</code> | PASS |
| <code>TestAbstractMetaClass::testValueConstructors(old style - private copy/default)</code> | PASS |
| <code>TestAbstractMetaClass::testValueConstructors(deleted copy/default)</code> | PASS |
| <code>TestAbstractMetaClass::testValueConstructors(default/deleted assignment)</code> | PASS |
| <code>TestAbstractMetaClass::testValueConstructors(default/deleted move assignment)</code> | PASS |
| <code>TestAbstractMetaClass::testValueConstructors(assignment from other type)</code> | PASS |
| <code>TestAbstractMetaClass::testValueConstructors(param-constructor, deleted move)</code> | PASS |
| <code>TestAbstractMetaClass::testIsPolymorphic()</code> | PASS |
| <code>TestAbstractMetaClass::testClassTypedefedBaseClass()</code> | PASS |
| <code>TestAbstractMetaClass::testFreeOperators(free)</code> | PASS |
| <code>TestAbstractMetaClass::testFreeOperators(free-friend-declared)</code> | PASS |
| <code>TestAbstractMetaClass::testFreeOperators(hidden friend)</code> | PASS |
| <code>TestAbstractMetaClass::testUsingMembers()</code> | PASS |
| <code>TestAbstractMetaClass::testUsingTemplateMembers(simple)</code> | PASS |
| <code>TestAbstractMetaClass::testUsingTemplateMembers(with-template-params)</code> | PASS |
| <code>TestAbstractMetaClass::testGenerateFunctions()</code> | PASS |
| <code>TestAbstractMetaClass::cleanupTestCase()</code> | PASS |

<a id="on-3"></a>

### 3. testabstractmetatype

**PASS** · exit 0 · 15 Qt Test results · 15 passed · E1 · UID 2000 · <code>entry-00002.log</code>

```sh
/usr/share/apiextractor/tests/testabstractmetatype
```

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>TestAbstractMetaType::initTestCase()</code> | PASS |
| <code>TestAbstractMetaType::parsing(primitive)</code> | PASS |
| <code>TestAbstractMetaType::parsing(ref)</code> | PASS |
| <code>TestAbstractMetaType::parsing(pointer)</code> | PASS |
| <code>TestAbstractMetaType::parsing(const ref)</code> | PASS |
| <code>TestAbstractMetaType::parsing(const pointer)</code> | PASS |
| <code>TestAbstractMetaType::parsing(const pointer const)</code> | PASS |
| <code>TestAbstractMetaType::testConstCharPtrType()</code> | PASS |
| <code>TestAbstractMetaType::testCharType()</code> | PASS |
| <code>TestAbstractMetaType::testTypedef()</code> | PASS |
| <code>TestAbstractMetaType::testTypedefWithTemplates()</code> | PASS |
| <code>TestAbstractMetaType::testApiVersionSupported()</code> | PASS |
| <code>TestAbstractMetaType::testApiVersionNotSupported()</code> | PASS |
| <code>TestAbstractMetaType::testObjectTypeUsedAsValue()</code> | PASS |
| <code>TestAbstractMetaType::cleanupTestCase()</code> | PASS |

<a id="on-4"></a>

### 4. testaddfunction

**PASS** · exit 0 · 21 Qt Test results · 21 passed · E1 · UID 2000 · <code>entry-00003.log</code>

```sh
/usr/share/apiextractor/tests/testaddfunction
```

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>TestAddFunction::initTestCase()</code> | PASS |
| <code>TestAddFunction::testParsingFuncNameAndConstness()</code> | PASS |
| <code>TestAddFunction::testAddFunction()</code> | PASS |
| <code>TestAddFunction::testAddFunctionConstructor()</code> | PASS |
| <code>TestAddFunction::testAddFunctionTagDefaultValues()</code> | PASS |
| <code>TestAddFunction::testAddFunctionCodeSnippets()</code> | PASS |
| <code>TestAddFunction::testAddFunctionWithoutParenteses()</code> | PASS |
| <code>TestAddFunction::testAddFunctionWithDefaultArgs()</code> | PASS |
| <code>TestAddFunction::testAddFunctionAtModuleLevel()</code> | PASS |
| <code>TestAddFunction::testAddFunctionWithVarargs()</code> | PASS |
| <code>TestAddFunction::testAddStaticFunction()</code> | PASS |
| <code>TestAddFunction::testAddGlobalFunction()</code> | PASS |
| <code>TestAddFunction::testAddFunctionWithApiVersion()</code> | PASS |
| <code>TestAddFunction::testModifyAddedFunction()</code> | PASS |
| <code>TestAddFunction::testAddFunctionOnTypedef()</code> | PASS |
| <code>TestAddFunction::testAddFunctionWithTemplateArg()</code> | PASS |
| <code>TestAddFunction::testAddFunctionTypeParser(empty)</code> | PASS |
| <code>TestAddFunction::testAddFunctionTypeParser(1-arg)</code> | PASS |
| <code>TestAddFunction::testAddFunctionTypeParser(2-args)</code> | PASS |
| <code>TestAddFunction::testAddFunctionTypeParser(template-var_args)</code> | PASS |
| <code>TestAddFunction::cleanupTestCase()</code> | PASS |

<a id="on-5"></a>

### 5. testarrayargument

**PASS** · exit 0 · 6 Qt Test results · 6 passed · E1 · UID 2000 · <code>entry-00004.log</code>

```sh
/usr/share/apiextractor/tests/testarrayargument
```

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>TestArrayArgument::initTestCase()</code> | PASS |
| <code>TestArrayArgument::testArrayArgumentWithSizeDefinedByInteger()</code> | PASS |
| <code>TestArrayArgument::testArraySignature()</code> | PASS |
| <code>TestArrayArgument::testArrayArgumentWithSizeDefinedByEnumValue()</code> | PASS |
| <code>TestArrayArgument::testArrayArgumentWithSizeDefinedByEnumValueFromGlobalEnum()</code> | PASS |
| <code>TestArrayArgument::cleanupTestCase()</code> | PASS |

<a id="on-6"></a>

### 6. testclangparser

**PASS** · exit 0 · 14 Qt Test results · 14 passed · E1 · UID 2000 · <code>entry-00005.log</code>

```sh
/usr/share/apiextractor/tests/testclangparser
```

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>TestClangParser::initTestCase()</code> | PASS |
| <code>TestClangParser::testClangTypeParsing(list)</code> | PASS |
| <code>TestClangParser::testClangTypeParsing(mapData)</code> | PASS |
| <code>TestClangParser::testClangTypeParsing(fail)</code> | PASS |
| <code>TestClangParser::testFunctionPointers()</code> | PASS |
| <code>TestClangParser::testParseTriplet(Invalid)</code> | PASS |
| <code>TestClangParser::testParseTriplet(Linux)</code> | PASS |
| <code>TestClangParser::testParseTriplet(Poky Linux)</code> | PASS |
| <code>TestClangParser::testParseTriplet(WindowsArm)</code> | PASS |
| <code>TestClangParser::testParseTriplet(Apple)</code> | PASS |
| <code>TestClangParser::testParseTriplet(AndroidArm32)</code> | PASS |
| <code>TestClangParser::testParseTriplet(AndroidArm64)</code> | PASS |
| <code>TestClangParser::testParseTriplet(iOS)</code> | PASS |
| <code>TestClangParser::cleanupTestCase()</code> | PASS |

<a id="on-7"></a>

### 7. testcodeinjection

**PASS** · exit 0 · 8 Qt Test results · 8 passed · E1 · UID 2000 · <code>entry-00006.log</code>

```sh
/usr/share/apiextractor/tests/testcodeinjection
```

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>TestCodeInjections::initTestCase()</code> | PASS |
| <code>TestCodeInjections::testReadFile(utf8)</code> | PASS |
| <code>TestCodeInjections::testReadFile(snippet)</code> | PASS |
| <code>TestCodeInjections::testInjectWithValidApiVersion()</code> | PASS |
| <code>TestCodeInjections::testInjectWithInvalidApiVersion()</code> | PASS |
| <code>TestCodeInjections::testTextStream()</code> | PASS |
| <code>TestCodeInjections::testTextStreamRst()</code> | PASS |
| <code>TestCodeInjections::cleanupTestCase()</code> | PASS |

<a id="on-8"></a>

### 8. testcontainer

**PASS** · exit 0 · 4 Qt Test results · 4 passed · E1 · UID 2000 · <code>entry-00007.log</code>

```sh
/usr/share/apiextractor/tests/testcontainer
```

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>TestContainer::initTestCase()</code> | PASS |
| <code>TestContainer::testContainerType()</code> | PASS |
| <code>TestContainer::testListOfValueType()</code> | PASS |
| <code>TestContainer::cleanupTestCase()</code> | PASS |

<a id="on-9"></a>

### 9. testconversionoperator

**PASS** · exit 0 · 7 Qt Test results · 7 passed · E1 · UID 2000 · <code>entry-00008.log</code>

```sh
/usr/share/apiextractor/tests/testconversionoperator
```

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>TestConversionOperator::initTestCase()</code> | PASS |
| <code>TestConversionOperator::testConversionOperator()</code> | PASS |
| <code>TestConversionOperator::testConversionOperatorOfDiscardedClass()</code> | PASS |
| <code>TestConversionOperator::testRemovedConversionOperator()</code> | PASS |
| <code>TestConversionOperator::testConversionOperatorReturningReference()</code> | PASS |
| <code>TestConversionOperator::testConversionOperatorReturningConstReference()</code> | PASS |
| <code>TestConversionOperator::cleanupTestCase()</code> | PASS |

<a id="on-10"></a>

### 10. testconversionruletag

**PASS** · exit 0 · 6 Qt Test results · 6 passed · E1 · UID 2000 · <code>entry-00009.log</code>

```sh
/usr/share/apiextractor/tests/testconversionruletag
```

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>TestConversionRuleTag::initTestCase()</code> | PASS |
| <code>TestConversionRuleTag::testConversionRuleTagWithFile()</code> | PASS |
| <code>TestConversionRuleTag::testConversionRuleTagReplace()</code> | PASS |
| <code>TestConversionRuleTag::testConversionRuleTagAdd()</code> | PASS |
| <code>TestConversionRuleTag::testConversionRuleTagWithInsertTemplate()</code> | PASS |
| <code>TestConversionRuleTag::cleanupTestCase()</code> | PASS |

<a id="on-11"></a>

### 11. testctorinformation

**PASS** · exit 0 · 4 Qt Test results · 4 passed · E1 · UID 2000 · <code>entry-00010.log</code>

```sh
/usr/share/apiextractor/tests/testctorinformation
```

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>TestCtorInformation::initTestCase()</code> | PASS |
| <code>TestCtorInformation::testCtorIsPrivate()</code> | PASS |
| <code>TestCtorInformation::testHasNonPrivateCtor()</code> | PASS |
| <code>TestCtorInformation::cleanupTestCase()</code> | PASS |

<a id="on-12"></a>

### 12. testdroptypeentries

**PASS** · exit 0 · 10 Qt Test results · 10 passed · E1 · UID 2000 · <code>entry-00011.log</code>

```sh
/usr/share/apiextractor/tests/testdroptypeentries
```

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>TestDropTypeEntries::initTestCase()</code> | PASS |
| <code>TestDropTypeEntries::testDropEntries()</code> | PASS |
| <code>TestDropTypeEntries::testDontDropEntries()</code> | PASS |
| <code>TestDropTypeEntries::testDropEntryWithChildTags()</code> | PASS |
| <code>TestDropTypeEntries::testDontDropEntryWithChildTags()</code> | PASS |
| <code>TestDropTypeEntries::testConditionalParsing(no-keywords)</code> | PASS |
| <code>TestDropTypeEntries::testConditionalParsing(skip-nested-condition)</code> | PASS |
| <code>TestDropTypeEntries::testConditionalParsing(both/check-not)</code> | PASS |
| <code>TestDropTypeEntries::testEntityParsing()</code> | PASS |
| <code>TestDropTypeEntries::cleanupTestCase()</code> | PASS |

<a id="on-13"></a>

### 13. testdtorinformation

**PASS** · exit 0 · 7 Qt Test results · 7 passed · E1 · UID 2000 · <code>entry-00012.log</code>

```sh
/usr/share/apiextractor/tests/testdtorinformation
```

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>TestDtorInformation::initTestCase()</code> | PASS |
| <code>TestDtorInformation::testDtorIsPrivate()</code> | PASS |
| <code>TestDtorInformation::testDtorIsProtected()</code> | PASS |
| <code>TestDtorInformation::testDtorIsVirtual()</code> | PASS |
| <code>TestDtorInformation::testDtorFromBaseIsVirtual()</code> | PASS |
| <code>TestDtorInformation::testClassWithVirtualDtorIsPolymorphic()</code> | PASS |
| <code>TestDtorInformation::cleanupTestCase()</code> | PASS |

<a id="on-14"></a>

### 14. testenum

**PASS** · exit 0 · 28 Qt Test results · 28 passed · E1 · UID 2000 · <code>entry-00013.log</code>

```sh
/usr/share/apiextractor/tests/testenum
```

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>TestEnum::initTestCase()</code> | PASS |
| <code>TestEnum::testEnumCppSignature()</code> | PASS |
| <code>TestEnum::testEnumWithApiVersion()</code> | PASS |
| <code>TestEnum::testAnonymousEnum()</code> | PASS |
| <code>TestEnum::testGlobalEnums()</code> | PASS |
| <code>TestEnum::testEnumValueFromNeighbourEnum()</code> | PASS |
| <code>TestEnum::testEnumValueFromExpression()</code> | PASS |
| <code>TestEnum::testPrivateEnum()</code> | PASS |
| <code>TestEnum::testTypedefEnum()</code> | PASS |
| <code>TestEnum::testEnumDefaultValues(global)</code> | PASS |
| <code>TestEnum::testEnumDefaultValues(global-int)</code> | PASS |
| <code>TestEnum::testEnumDefaultValues(global-hex-int)</code> | PASS |
| <code>TestEnum::testEnumDefaultValues(global-int-cast)</code> | PASS |
| <code>TestEnum::testEnumDefaultValues(namespace-enum-int)</code> | PASS |
| <code>TestEnum::testEnumDefaultValues(namespace-enum-hex-int)</code> | PASS |
| <code>TestEnum::testEnumDefaultValues(namespace-enum-qualified)</code> | PASS |
| <code>TestEnum::testEnumDefaultValues(namespace-enum-unqualified)</code> | PASS |
| <code>TestEnum::testEnumDefaultValues(namespace-enum-int-cast)</code> | PASS |
| <code>TestEnum::testEnumDefaultValues(namespace-option-int)</code> | PASS |
| <code>TestEnum::testEnumDefaultValues(namespace-option-expression)</code> | PASS |
| <code>TestEnum::testEnumDefaultValues(namespace-option-expression1)</code> | PASS |
| <code>TestEnum::testEnumDefaultValues(namespace-option-expression2)</code> | PASS |
| <code>TestEnum::testEnumDefaultValues(namespace-option-expression-paren)</code> | PASS |
| <code>TestEnum::testEnumDefaultValues(namespace-option-int-cast)</code> | PASS |
| <code>TestEnum::testEnumDefaultValues(namespace-options-int-cast)</code> | PASS |
| <code>TestEnum::testEnumDefaultValues(namespace-option-cast-expression1)</code> | PASS |
| <code>TestEnum::testEnumDefaultValues(namespace-option-cast-expression2)</code> | PASS |
| <code>TestEnum::cleanupTestCase()</code> | PASS |

<a id="on-15"></a>

### 15. testextrainclude

**PASS** · exit 0 · 4 Qt Test results · 4 passed · E1 · UID 2000 · <code>entry-00014.log</code>

```sh
/usr/share/apiextractor/tests/testextrainclude
```

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>TestExtraInclude::initTestCase()</code> | PASS |
| <code>TestExtraInclude::testClassExtraInclude()</code> | PASS |
| <code>TestExtraInclude::testGlobalExtraIncludes()</code> | PASS |
| <code>TestExtraInclude::cleanupTestCase()</code> | PASS |

<a id="on-16"></a>

### 16. testfunctiontag

**PASS** · exit 0 · 5 Qt Test results · 5 passed · E1 · UID 2000 · <code>entry-00015.log</code>

```sh
/usr/share/apiextractor/tests/testfunctiontag
```

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>TestFunctionTag::initTestCase()</code> | PASS |
| <code>TestFunctionTag::testFunctionTagForSpecificSignature()</code> | PASS |
| <code>TestFunctionTag::testFunctionTagForAllSignatures()</code> | PASS |
| <code>TestFunctionTag::testRenameGlobalFunction()</code> | PASS |
| <code>TestFunctionTag::cleanupTestCase()</code> | PASS |

<a id="on-17"></a>

### 17. testimplicitconversions

**PASS** · exit 0 · 6 Qt Test results · 6 passed · E1 · UID 2000 · <code>entry-00016.log</code>

```sh
/usr/share/apiextractor/tests/testimplicitconversions
```

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>TestImplicitConversions::initTestCase()</code> | PASS |
| <code>TestImplicitConversions::testWithPrivateCtors()</code> | PASS |
| <code>TestImplicitConversions::testWithModifiedVisibility()</code> | PASS |
| <code>TestImplicitConversions::testWithAddedCtor()</code> | PASS |
| <code>TestImplicitConversions::testWithExternalConversionOperator()</code> | PASS |
| <code>TestImplicitConversions::cleanupTestCase()</code> | PASS |

<a id="on-18"></a>

### 18. testinserttemplate

**PASS** · exit 0 · 4 Qt Test results · 4 passed · E1 · UID 2000 · <code>entry-00017.log</code>

```sh
/usr/share/apiextractor/tests/testinserttemplate
```

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>TestInsertTemplate::initTestCase()</code> | PASS |
| <code>TestInsertTemplate::testInsertTemplateOnClassInjectCode()</code> | PASS |
| <code>TestInsertTemplate::testInsertTemplateOnModuleInjectCode()</code> | PASS |
| <code>TestInsertTemplate::cleanupTestCase()</code> | PASS |

<a id="on-19"></a>

### 19. testmodifydocumentation

**PASS** · exit 0 · 4 Qt Test results · 4 passed · E1 · UID 2000 · <code>entry-00018.log</code>

```sh
/usr/share/apiextractor/tests/testmodifydocumentation
```

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>TestModifyDocumentation::initTestCase()</code> | PASS |
| <code>TestModifyDocumentation::testModifyDocumentation()</code> | PASS |
| <code>TestModifyDocumentation::testInjectAddedFunctionDocumentation()</code> | PASS |
| <code>TestModifyDocumentation::cleanupTestCase()</code> | PASS |

<a id="on-20"></a>

### 20. testmodifyfunction

**PASS** · exit 0 · 19 Qt Test results · 19 passed · E1 · UID 2000 · <code>entry-00019.log</code>

```sh
/usr/share/apiextractor/tests/testmodifyfunction
```

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>TestModifyFunction::initTestCase()</code> | PASS |
| <code>TestModifyFunction::testOwnershipTransfer()</code> | PASS |
| <code>TestModifyFunction::testWithApiVersion()</code> | PASS |
| <code>TestModifyFunction::testAllowThread()</code> | PASS |
| <code>TestModifyFunction::testRenameArgument(fixed_string)</code> | PASS |
| <code>TestModifyFunction::testRenameArgument(regular_expression)</code> | PASS |
| <code>TestModifyFunction::invalidateAfterUse()</code> | PASS |
| <code>TestModifyFunction::testGlobalFunctionModification()</code> | PASS |
| <code>TestModifyFunction::testScopedModifications(none)</code> | PASS |
| <code>TestModifyFunction::testScopedModifications(modify-function1)</code> | PASS |
| <code>TestModifyFunction::testScopedModifications(modify-function2)</code> | PASS |
| <code>TestModifyFunction::testScopedModifications(typesystem-on)</code> | PASS |
| <code>TestModifyFunction::testScopedModifications(class-on)</code> | PASS |
| <code>TestModifyFunction::testScopedModifications(baseclass-on)</code> | PASS |
| <code>TestModifyFunction::testScopedModifications(override-class-on)</code> | PASS |
| <code>TestModifyFunction::testSnakeCaseRenaming(s1)</code> | PASS |
| <code>TestModifyFunction::testSnakeCaseRenaming(s2)</code> | PASS |
| <code>TestModifyFunction::testSnakeCaseRenaming(consecutive-uppercase)</code> | PASS |
| <code>TestModifyFunction::cleanupTestCase()</code> | PASS |

<a id="on-21"></a>

### 21. testmultipleinheritance

**PASS** · exit 0 · 3 Qt Test results · 3 passed · E1 · UID 2000 · <code>entry-00020.log</code>

```sh
/usr/share/apiextractor/tests/testmultipleinheritance
```

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>TestMultipleInheritance::initTestCase()</code> | PASS |
| <code>TestMultipleInheritance::testVirtualClass()</code> | PASS |
| <code>TestMultipleInheritance::cleanupTestCase()</code> | PASS |

<a id="on-22"></a>

### 22. testnamespace

**PASS** · exit 0 · 4 Qt Test results · 4 passed · E1 · UID 2000 · <code>entry-00021.log</code>

```sh
/usr/share/apiextractor/tests/testnamespace
```

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>NamespaceTest::initTestCase()</code> | PASS |
| <code>NamespaceTest::testNamespaceMembers()</code> | PASS |
| <code>NamespaceTest::testNamespaceInnerClassMembers()</code> | PASS |
| <code>NamespaceTest::cleanupTestCase()</code> | PASS |

<a id="on-23"></a>

### 23. testnestedtypes

**PASS** · exit 0 · 4 Qt Test results · 4 passed · E1 · UID 2000 · <code>entry-00022.log</code>

```sh
/usr/share/apiextractor/tests/testnestedtypes
```

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>TestNestedTypes::initTestCase()</code> | PASS |
| <code>TestNestedTypes::testNestedTypesModifications()</code> | PASS |
| <code>TestNestedTypes::testDuplicationOfNestedTypes()</code> | PASS |
| <code>TestNestedTypes::cleanupTestCase()</code> | PASS |

<a id="on-24"></a>

### 24. testnumericaltypedef

**PASS** · exit 0 · 4 Qt Test results · 4 passed · E1 · UID 2000 · <code>entry-00023.log</code>

```sh
/usr/share/apiextractor/tests/testnumericaltypedef
```

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>TestNumericalTypedef::initTestCase()</code> | PASS |
| <code>TestNumericalTypedef::testNumericalTypedef()</code> | PASS |
| <code>TestNumericalTypedef::testUnsignedNumericalTypedef()</code> | PASS |
| <code>TestNumericalTypedef::cleanupTestCase()</code> | PASS |

<a id="on-25"></a>

### 25. testprimitivetypetag

**PASS** · exit 0 · 3 Qt Test results · 3 passed · E1 · UID 2000 · <code>entry-00024.log</code>

```sh
/usr/share/apiextractor/tests/testprimitivetypetag
```

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>TestPrimitiveTypeTag::initTestCase()</code> | PASS |
| <code>TestPrimitiveTypeTag::testPrimitiveTypeDefaultConstructor()</code> | PASS |
| <code>TestPrimitiveTypeTag::cleanupTestCase()</code> | PASS |

<a id="on-26"></a>

### 26. testrefcounttag

**PASS** · exit 0 · 4 Qt Test results · 4 passed · E1 · UID 2000 · <code>entry-00025.log</code>

```sh
/usr/share/apiextractor/tests/testrefcounttag
```

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>TestRefCountTag::initTestCase()</code> | PASS |
| <code>TestRefCountTag::testReferenceCountTag()</code> | PASS |
| <code>TestRefCountTag::testWithApiVersion()</code> | PASS |
| <code>TestRefCountTag::cleanupTestCase()</code> | PASS |

<a id="on-27"></a>

### 27. testreferencetopointer

**PASS** · exit 0 · 3 Qt Test results · 3 passed · E1 · UID 2000 · <code>entry-00026.log</code>

```sh
/usr/share/apiextractor/tests/testreferencetopointer
```

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>TestReferenceToPointer::initTestCase()</code> | PASS |
| <code>TestReferenceToPointer::testReferenceToPointerArgument()</code> | PASS |
| <code>TestReferenceToPointer::cleanupTestCase()</code> | PASS |

<a id="on-28"></a>

### 28. testremovefield

**PASS** · exit 0 · 4 Qt Test results · 4 passed · E1 · UID 2000 · <code>entry-00027.log</code>

```sh
/usr/share/apiextractor/tests/testremovefield
```

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>TestRemoveField::initTestCase()</code> | PASS |
| <code>TestRemoveField::testRemoveField()</code> | PASS |
| <code>TestRemoveField::testConstExprField()</code> | PASS |
| <code>TestRemoveField::cleanupTestCase()</code> | PASS |

<a id="on-29"></a>

### 29. testremoveimplconv

**PASS** · exit 0 · 3 Qt Test results · 3 passed · E1 · UID 2000 · <code>entry-00028.log</code>

```sh
/usr/share/apiextractor/tests/testremoveimplconv
```

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>TestRemoveImplConv::initTestCase()</code> | PASS |
| <code>TestRemoveImplConv::testRemoveImplConv()</code> | PASS |
| <code>TestRemoveImplConv::cleanupTestCase()</code> | PASS |

<a id="on-30"></a>

### 30. testremoveoperatormethod

**PASS** · exit 0 · 3 Qt Test results · 3 passed · E1 · UID 2000 · <code>entry-00029.log</code>

```sh
/usr/share/apiextractor/tests/testremoveoperatormethod
```

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>TestRemoveOperatorMethod::initTestCase()</code> | PASS |
| <code>TestRemoveOperatorMethod::testRemoveOperatorMethod()</code> | PASS |
| <code>TestRemoveOperatorMethod::cleanupTestCase()</code> | PASS |

<a id="on-31"></a>

### 31. testresolvetype

**PASS** · exit 0 · 21 Qt Test results · 21 passed · E1 · UID 2000 · <code>entry-00030.log</code>

```sh
/usr/share/apiextractor/tests/testresolvetype
```

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>TestResolveType::initTestCase()</code> | PASS |
| <code>TestResolveType::testResolveReturnTypeFromParentScope()</code> | PASS |
| <code>TestResolveType::testFixDefaultArguments(int)</code> | PASS |
| <code>TestResolveType::testFixDefaultArguments(int-macro)</code> | PASS |
| <code>TestResolveType::testFixDefaultArguments(int-enum)</code> | PASS |
| <code>TestResolveType::testFixDefaultArguments(list)</code> | PASS |
| <code>TestResolveType::testFixDefaultArguments(partially qualified list)</code> | PASS |
| <code>TestResolveType::testFixDefaultArguments(qualified class field)</code> | PASS |
| <code>TestResolveType::testFixDefaultArguments(partially qualified class field)</code> | PASS |
| <code>TestResolveType::testFixDefaultArguments(unqualified class field)</code> | PASS |
| <code>TestResolveType::testFixDefaultArguments(class from qualified class field)</code> | PASS |
| <code>TestResolveType::testFixDefaultArguments(class from partially qualified class field)</code> | PASS |
| <code>TestResolveType::testFixDefaultArguments(class from unqualified class field)</code> | PASS |
| <code>TestResolveType::testFixDefaultArguments(self from qualified class field)</code> | PASS |
| <code>TestResolveType::testFixDefaultArguments(self from partially qualified class field)</code> | PASS |
| <code>TestResolveType::testFixDefaultArguments(self from unqualified class field)</code> | PASS |
| <code>TestResolveType::testFixDefaultArguments(self from qualified enum)</code> | PASS |
| <code>TestResolveType::testFixDefaultArguments(self from enum)</code> | PASS |
| <code>TestResolveType::testFixDefaultArguments(enum from static field)</code> | PASS |
| <code>TestResolveType::testCppTypes()</code> | PASS |
| <code>TestResolveType::cleanupTestCase()</code> | PASS |

<a id="on-32"></a>

### 32. testreverseoperators

**PASS** · exit 0 · 5 Qt Test results · 5 passed · E1 · UID 2000 · <code>entry-00031.log</code>

```sh
/usr/share/apiextractor/tests/testreverseoperators
```

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>TestReverseOperators::initTestCase()</code> | PASS |
| <code>TestReverseOperators::testReverseSum()</code> | PASS |
| <code>TestReverseOperators::testReverseSumWithAmbiguity()</code> | PASS |
| <code>TestReverseOperators::testSpaceshipOperator()</code> | PASS |
| <code>TestReverseOperators::cleanupTestCase()</code> | PASS |

<a id="on-33"></a>

### 33. testtemplates

**PASS** · exit 0 · 18 Qt Test results · 18 passed · E1 · UID 2000 · <code>entry-00032.log</code>

```sh
/usr/share/apiextractor/tests/testtemplates
```

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>TestTemplates::initTestCase()</code> | PASS |
| <code>TestTemplates::testTemplateOnContainers()</code> | PASS |
| <code>TestTemplates::testTemplateWithNamespace()</code> | PASS |
| <code>TestTemplates::testTemplateValueAsArgument()</code> | PASS |
| <code>TestTemplates::testTemplatePointerAsArgument()</code> | PASS |
| <code>TestTemplates::testTemplateReferenceAsArgument()</code> | PASS |
| <code>TestTemplates::testTemplateParameterFixup()</code> | PASS |
| <code>TestTemplates::testInheritanceFromContainterTemplate()</code> | PASS |
| <code>TestTemplates::testTemplateInheritanceMixedWithForwardDeclaration()</code> | PASS |
| <code>TestTemplates::testTemplateInheritanceMixedWithNamespaceAndForwardDeclaration()</code> | PASS |
| <code>TestTemplates::testTypedefOfInstantiationOfTemplateClass()</code> | PASS |
| <code>TestTemplates::testContainerTypeIncompleteArgument()</code> | PASS |
| <code>TestTemplates::testNonTypeTemplates()</code> | PASS |
| <code>TestTemplates::testTemplateTypeDefs(global-namespace)</code> | PASS |
| <code>TestTemplates::testTemplateTypeDefs(namespace-Std)</code> | PASS |
| <code>TestTemplates::testTemplateTypeDefs(nested-class)</code> | PASS |
| <code>TestTemplates::testTemplateTypeAliases()</code> | PASS |
| <code>TestTemplates::cleanupTestCase()</code> | PASS |

<a id="on-34"></a>

### 34. testtoposort

**PASS** · exit 0 · 5 Qt Test results · 5 passed · E1 · UID 2000 · <code>entry-00033.log</code>

```sh
/usr/share/apiextractor/tests/testtoposort
```

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>TestTopoSort::initTestCase()</code> | PASS |
| <code>TestTopoSort::testTopoSort(DAG)</code> | PASS |
| <code>TestTopoSort::testTopoSort(No edges)</code> | PASS |
| <code>TestTopoSort::testTopoSort(Cyclic)</code> | PASS |
| <code>TestTopoSort::cleanupTestCase()</code> | PASS |

<a id="on-35"></a>

### 35. testtyperevision

**PASS** · exit 0 · 7 Qt Test results · 7 passed · E1 · UID 2000 · <code>entry-00034.log</code>

```sh
/usr/share/apiextractor/tests/testtyperevision
```

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>TestTypeRevision::initTestCase()</code> | PASS |
| <code>TestTypeRevision::testRevisionAttr()</code> | PASS |
| <code>TestTypeRevision::testVersion(none)</code> | PASS |
| <code>TestTypeRevision::testVersion(1.0)</code> | PASS |
| <code>TestTypeRevision::testVersion(2.0)</code> | PASS |
| <code>TestTypeRevision::testVersion(3.0)</code> | PASS |
| <code>TestTypeRevision::cleanupTestCase()</code> | PASS |

<a id="on-36"></a>

### 36. testvaluetypedefaultctortag

**PASS** · exit 0 · 3 Qt Test results · 3 passed · E1 · UID 2000 · <code>entry-00035.log</code>

```sh
/usr/share/apiextractor/tests/testvaluetypedefaultctortag
```

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>TestValueTypeDefaultCtorTag::initTestCase()</code> | PASS |
| <code>TestValueTypeDefaultCtorTag::testValueTypeDefaultCtorTagArgument()</code> | PASS |
| <code>TestValueTypeDefaultCtorTag::cleanupTestCase()</code> | PASS |

<a id="on-37"></a>

### 37. testvoidarg

**PASS** · exit 0 · 5 Qt Test results · 5 passed · E1 · UID 2000 · <code>entry-00036.log</code>

```sh
/usr/share/apiextractor/tests/testvoidarg
```

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>TestVoidArg::initTestCase()</code> | PASS |
| <code>TestVoidArg::testVoidParsedFunction()</code> | PASS |
| <code>TestVoidArg::testVoidPointerParsedFunction()</code> | PASS |
| <code>TestVoidArg::testVoidAddedFunction()</code> | PASS |
| <code>TestVoidArg::cleanupTestCase()</code> | PASS |

<a id="on-38"></a>

### 38. qtxmltosphinxtest

**PASS** · exit 0 · 17 Qt Test results · 16 passed, 1 expected failure · E1 · UID 2000 · <code>entry-00037.log</code>

```sh
/usr/share/shiboken6/tests/qtxmltosphinxtest
```

The suite recorded an expected failure.

Qt includes setup and cleanup checks in its totals.


| Case | Result |
|---|---|
| <code>QtXmlToSphinxTest::initTestCase()</code> | PASS |
| <code>QtXmlToSphinxTest::testTable(emptyString)</code> | PASS |
| <code>QtXmlToSphinxTest::testTable(testSimpleTable)</code> | PASS |
| <code>QtXmlToSphinxTest::testTable(testColSpan)</code> | PASS |
| <code>QtXmlToSphinxTest::testTable(testRowSpan)</code> | PASS |
| <code>QtXmlToSphinxTest::testTable(testComplexTable)</code> | PASS |
| <code>QtXmlToSphinxTest::testTable(testRowSpan2)</code> | PASS |
| <code>QtXmlToSphinxTest::testTable(testNestedList)</code> | PASS |
| <code>QtXmlToSphinxTest::testTable(testBrokenTable) testBrokenTable fails</code> | XFAIL |
| <code>QtXmlToSphinxTest::testTable(testBrokenTable)</code> | PASS |
| <code>QtXmlToSphinxTest::testTableFormatting(normal)</code> | PASS |
| <code>QtXmlToSphinxTest::testTableFormatting(multi-line)</code> | PASS |
| <code>QtXmlToSphinxTest::testTableFormattingIoDevice(normal)</code> | PASS |
| <code>QtXmlToSphinxTest::testTableFormattingIoDevice(multi-line)</code> | PASS |
| <code>QtXmlToSphinxTest::testSnippetExtraction(c++)</code> | PASS |
| <code>QtXmlToSphinxTest::testSnippetExtraction(Python)</code> | PASS |
| <code>QtXmlToSphinxTest::cleanupTestCase()</code> | PASS |


<details>
<summary>Installation, verification and smoke commands</summary>

**install** · exit 0

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/python-pyside6-6.12.0-4.1.nor.it20261201on.x86_64.rpm /bundle/rpms/python-shiboken6-6.12.0-4.1.nor.it20261201on.x86_64.rpm /bundle/rpms/shiboken6-6.12.0-4.1.nor.it20261201on.x86_64.rpm clang python-pytest diffutils
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' python-pyside6 python-shiboken6 shiboken6
```

**dependency-check** · exit 0

```sh
dnf check
```

**rpm-verify** · exit 0

```sh
rpm -V python-pyside6 python-shiboken6 shiboken6
```

**smoke-0** · exit 0

```sh
python3 -c 'from PySide6.QtCore import qVersion; print(qVersion())'
```

</details>
