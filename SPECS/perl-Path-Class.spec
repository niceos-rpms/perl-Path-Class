Name:           perl-Path-Class
Version:        0.37
Release:        1%{?dist}
Summary:        Cross-platform path manipulation for Perl
Summary(ru):    Кроссплатформенная работа с путями в Perl
License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/Path-Class
Source0:        https://cpan.metacpan.org/authors/id/K/KW/KWILLIAMS/Path-Class-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

# RU: Инструменты Perl для сборки.
# EN: Perl build toolchain.
BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker) >= 7.32

# RU: Зависимости модуля (используются и при сборке, и при выполнении).
# EN: Module dependencies (used for both build and runtime).
BuildRequires:  perl(Carp)
BuildRequires:  perl(Cwd)
BuildRequires:  perl(Exporter)
BuildRequires:  perl(File::Copy)
BuildRequires:  perl(File::Path)
BuildRequires:  perl(File::Spec) >= 3.26
BuildRequires:  perl(File::stat)
BuildRequires:  perl(File::Temp)
BuildRequires:  perl(IO::Dir)
BuildRequires:  perl(IO::File)
BuildRequires:  perl(overload)
BuildRequires:  perl(parent)
BuildRequires:  perl(Perl::OSType)
BuildRequires:  perl(Scalar::Util)
BuildRequires:  perl(strict)
BuildRequires:  perl(warnings)

# RU: Тестовый набор.
# EN: Test suite.
BuildRequires:  perl(Test)
BuildRequires:  perl(Test::More) >= 0.88

# RU: Зависимости времени выполнения.
# EN: Runtime dependencies.
Requires:       perl(File::Copy)
Requires:       perl(Perl::OSType)

%description
Path::Class is a Perl module that provides a simple, cross-platform, object-oriented
interface for working with file and directory paths. It abstracts differences between
path formats on various operating systems (Unix, Windows, and others) and offers
convenient methods for path manipulation.

%description -l ru
Path::Class — это Perl-модуль для удобной и кроссплатформенной работы с путями
к файлам и каталогам. Он абстрагирует различия между форматами путей в разных
операционных системах (Unix, Windows и др.) и предоставляет объектный интерфейс
для манипуляций с путями.

Модуль поддерживает большинство платформ, на которых работает Perl, включая
Unix-подобные системы, Windows, macOS, Cygwin, OS/2 и другие.

%prep
%autosetup -n Path-Class-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

%make_build

%install
%make_install

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} %{buildroot}

%check
%make_build test

%files -f %{name}.files
%license LICENSE
%doc Changes README

%changelog
* Fri Jan 16 2026 NiceOS Team <niceos@ncsgp.ru> - 0.37-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
