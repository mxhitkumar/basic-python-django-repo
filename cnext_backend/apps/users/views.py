import copy, hashlib, datetime
from django.conf import settings
from django.shortcuts import render
from django.http import Http404
from django.http import HttpResponse, JsonResponse
from django.http import HttpResponseRedirect, HttpResponsePermanentRedirect
from django.shortcuts import redirect
from django.contrib.auth import login as django_login, authenticate, logout as django_logout
from django.shortcuts import get_object_or_404
from django.urls import reverse
