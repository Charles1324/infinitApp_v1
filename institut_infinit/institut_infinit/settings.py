from pathlib import Path
import os


# Pour importer les variables d'environnement.
import dotenv
dotenv.load_dotenv()

# Le temps des cookies avant un auto-logout ( nombre de secondes par minutes * 15 minutes par exemple )
SESSION_COOKIE_AGE = 60 * 60
SESSION_SAVE_EVERY_REQUEST = True

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent
TEMPLATE_FOLDER_PATH = '/institut_infinit/templates'



# Quick-start development settings - unsuitable for production
# See https://docs.djangoproject.com/en/5.0/howto/deployment/checklist/

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = 'django-insecure-=v6^b0fox)&0^n4pxcg8$nsgjdtb9dytql15l+nth&-r)54lb1'

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True


ALLOWED_HOSTS = []

EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_USE_TLS = True
EMAIL_PORT = 587 # si le port est 587 il faut mettre "EMAIL_USE_TLS = True" et si c'est 465 il faut mettre "EMAIL_USE_SSL = True"
EMAIL_HOST = 'smtp.ionos.com' # ********** Dois être modifier si ce n'est pas un gmail **********
EMAIL_FROM = 'donotreply@institutinfinit.com' # Mettre l'addresse mail de la client ex : institutinfinit@gmail.com
EMAIL_HOST_USER = 'donotreply@institutinfinit.com'  # Mettre l'addresse mail de la client ex : institutinfinit@gmail.com
EMAIL_HOST_PASSWORD = 'Infinit8127!' # Activer la validation a deux étape du mail et créer un mot de passe d'application


# Application definition
AUTHENTICATION_BACKENDS = [
    'django.contrib.auth.backends.ModelBackend',
]

INSTALLED_APPS = [
  
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'django_q',
    'boutique',
    'admin',
    'caisse',
    
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'institut_infinit.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [str(BASE_DIR) + str(TEMPLATE_FOLDER_PATH)],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'admin.context_processors.new_orders_count',
                'boutique.context_processors.treatments',
                'boutique.context_processors.cart_products_count',
            ],
        },
    },
]

WSGI_APPLICATION = 'institut_infinit.wsgi.application'


# Database
# https://docs.djangoproject.com/en/5.0/ref/settings/#databases

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': os.environ.get("DB_Name"),
        'USER': os.environ.get("DB_User"),
        'PASSWORD': os.environ.get("DB_Password"),
        'HOST': os.environ.get("DB_Host"),
        'PORT': os.environ.get("DB_Port"),
    }
}


# Password validation
# https://docs.djangoproject.com/en/5.0/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Internationalization
# https://docs.djangoproject.com/en/5.0/topics/i18n/

LANGUAGE_CODE = 'en-us'

TIME_ZONE = 'EST'

USE_I18N = True

USE_TZ = False


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/5.0/howto/static-files/

STATIC_URL = '/static/'

STATICFILES_DIRS = [
    BASE_DIR / "static",
]

STATIC_ROOT = os.path.join(BASE_DIR)

# Default primary key field type
# https://docs.djangoproject.com/en/5.0/ref/settings/#default-auto-field

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

SECURE_CROSS_ORIGIN_OPENER_POLICY='None'


Q_CLUSTER = {
    'name': 'institut_infinit',
    'workers': 8,
    'timeout': 60,
    'broker_class': 'admin.broker.CustomBroker'
}

Q_CLUSTER = {
    'name': 'institut_infinit',
    'workers': 8,
    'recycle': 500,
    'timeout': 60,
    'compress': True,
    'save_limit': 250,
    'queue_limit': 500,
    'cpu_affinity': 1,
    'label': 'Django Q',
    'redis': {
        'host': '127.0.0.1',
        'port': 6379,
        'db': 0, }
}